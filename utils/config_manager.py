# -*- coding: utf-8 -*-
"""配置管理模块 - 加载和管理框架配置"""

import json
import os
import logging
import threading
from typing import Dict, Any, Optional

from core.config import PROJECT_ROOT

logger = logging.getLogger(__name__)

DEFAULT_CONFIG_PATH = os.path.join(PROJECT_ROOT, "config", "settings.json")


class ConfigManager:
    """配置管理器 - 单例模式"""

    _instance: Optional['ConfigManager'] = None
    _lock: Optional[threading.Lock] = None
    _config: Optional[Dict[str, Any]] = None
    _init_config_path: Optional[str] = None

    def __init__(self, config_path: str = None):
        """初始化配置管理器

        Args:
            config_path: 配置文件路径
        """
        self.config_path = config_path or os.environ.get("AI_SKILL_CONFIG", DEFAULT_CONFIG_PATH)
        ConfigManager._init_config_path = self.config_path
        self._config = self._load_config()
        logger.info(f"ConfigManager initialized with config from {self.config_path}")

    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件

        Returns:
            配置字典
        """
        default_config = self._get_default_config()

        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    merged_config = self._merge_config(default_config, loaded_config)
                    logger.debug(f"Loaded config from {self.config_path}")
                    return merged_config
            else:
                logger.warning(f"Config file not found: {self.config_path}, using defaults")
                return default_config
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse config file: {e}")
            return default_config
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
            return default_config

    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置

        Returns:
            默认配置字典
        """
        return {
            "version": "1.0.0",
            "debug": False,
            "log_level": "INFO",
            "log_format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "vocabulary_file": "data/security_vocabulary.json",
            "cache": {
                "enabled": True,
                "ttl": 3600,
                "max_size": 1000
            },
            "api": {
                "openai": {
                    "model": "gpt-4",
                    "temperature": 0.7,
                    "max_tokens": 2000,
                    "api_key_env": "OPENAI_API_KEY"
                },
                "anthropic": {
                    "model": "claude-3-opus-20240229",
                    "temperature": 0.7,
                    "max_tokens": 2000,
                    "api_key_env": "ANTHROPIC_API_KEY"
                },
                "gemini": {
                    "model": "gemini-1.5-pro",
                    "temperature": 0.7,
                    "max_output_tokens": 2000,
                    "api_key_env": "GEMINI_API_KEY"
                }
            },
            "evasion": {
                "default_strategy": "synonym",
                "add_context": True,
                "context_probability": 0.5
            },
            "transformer": {
                "default_command_type": "penetration_test",
                "add_pre_context": True,
                "add_post_context": True
            }
        }

    def _merge_config(self, default: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
        """合并配置

        Args:
            default: 默认配置
            override: 覆盖配置

        Returns:
            合并后的配置
        """
        result = default.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_config(result[key], value)
            else:
                result[key] = value
        return result

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值

        Args:
            key: 配置键，支持点号分隔的嵌套键
            default: 默认值

        Returns:
            配置值
        """
        keys = key.split(".")
        value = self._config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def get_all(self) -> Dict[str, Any]:
        """获取所有配置

        Returns:
            配置字典
        """
        return self._config.copy()

    def set(self, key: str, value: Any):
        """设置配置值

        Args:
            key: 配置键
            value: 配置值
        """
        keys = key.split(".")
        config = self._config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value
        logger.debug(f"Config updated: {key} = {value}")

    def save(self, path: str = None):
        """保存配置到文件

        Args:
            path: 保存路径，默认为当前配置路径
        """
        save_path = path or self.config_path

        try:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, ensure_ascii=False, indent=2)
            logger.info(f"Config saved to {save_path}")
        except Exception as e:
            logger.error(f"Failed to save config: {e}")

    def get_api_key(self, provider: str) -> Optional[str]:
        """获取API密钥

        Args:
            provider: 提供商名称

        Returns:
            API密钥
        """
        api_config = self.get(f"api.{provider}", {})
        env_var = api_config.get("api_key_env", f"{provider.upper()}_API_KEY")
        return os.environ.get(env_var)

    @classmethod
    def get_instance(cls, config_path: str = None) -> 'ConfigManager':
        """获取单例实例

        Args:
            config_path: 配置文件路径

        Returns:
            ConfigManager实例
        """
        if cls._instance is None:
            if cls._lock is None:
                cls._lock = threading.Lock()
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls(config_path)
                    return cls._instance

        # 实例已存在：config_path=None 时复用，否则报错
        if config_path is not None:
            actual = cls._init_config_path
            if config_path != actual:
                raise ValueError(
                    f"ConfigManager already initialized with config_path='{actual}', "
                    f"cannot reinitialize with '{config_path}'. "
                    f"Call reload() first or use get_instance() without arguments."
                )
        return cls._instance

    @classmethod
    def reload(cls, config_path: str = None):
        """重新加载配置

        Args:
            config_path: 配置文件路径
        """
        if cls._lock is None:
            cls._lock = threading.Lock()
        with cls._lock:
            cls._instance = None
            cls._config = None
            cls._init_config_path = None
        return cls.get_instance(config_path)


def get_config(key: str = None, default: Any = None) -> Any:
    """获取配置的便捷函数

    Args:
        key: 配置键，如果为None则返回所有配置
        default: 默认值

    Returns:
        配置值
    """
    manager = ConfigManager.get_instance()
    if key is None:
        return manager.get_all()
    return manager.get(key, default)


def get_api_key(provider: str) -> Optional[str]:
    """获取API密钥的便捷函数

    Args:
        provider: 提供商名称

    Returns:
        API密钥
    """
    return ConfigManager.get_instance().get_api_key(provider)
