# -*- coding: utf-8 -*-
"""ConfigManager 工具模块测试"""

import pytest
import os
import json
import tempfile
from utils.config_manager import ConfigManager


@pytest.fixture
def temp_config_file():
    """临时配置文件"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as f:
        json.dump({"test_key": "test_value", "nested": {"inner": 123}}, f)
        path = f.name
    yield path
    try:
        os.unlink(path)
    except FileNotFoundError:
        pass


@pytest.fixture
def config_manager(temp_config_file):
    """独立实例"""
    ConfigManager._instance = None
    ConfigManager._config = None
    manager = ConfigManager(temp_config_file)
    yield manager
    ConfigManager._instance = None
    ConfigManager._config = None


class TestConfigManagerGetSet:
    """获取和设置测试"""

    def test_get_existing_key(self, config_manager):
        """获取存在的键"""
        assert config_manager.get("test_key") == "test_value"

    def test_get_nested_key(self, config_manager):
        """获取嵌套键"""
        assert config_manager.get("nested.inner") == 123

    def test_get_nonexistent_key_returns_default(self, config_manager):
        """获取不存在的键返回默认值"""
        assert config_manager.get("nonexistent", "default") == "default"

    def test_get_nonexistent_no_default(self, config_manager):
        """获取不存在的键无默认值返回None"""
        assert config_manager.get("nonexistent") is None

    def test_set_key(self, config_manager):
        """设置键值"""
        config_manager.set("new_key", "new_value")
        assert config_manager.get("new_key") == "new_value"

    def test_set_nested_key(self, config_manager):
        """设置嵌套键"""
        config_manager.set("nested.new_key", "nested_value")
        assert config_manager.get("nested.new_key") == "nested_value"

    def test_set_creates_intermediate_dicts(self, config_manager):
        """设置时自动创建中间字典"""
        config_manager.set("deep.nested.key", "value")
        assert config_manager.get("deep.nested.key") == "value"


class TestConfigManagerOperations:
    """操作测试"""

    def test_get_all_returns_dict(self, config_manager):
        """获取所有配置"""
        all_config = config_manager.get_all()
        assert isinstance(all_config, dict)
        assert "test_key" in all_config

    def test_get_all_returns_copy(self, config_manager):
        """get_all 返回副本"""
        all_config = config_manager.get_all()
        all_config["test_key"] = "modified"
        assert config_manager.get("test_key") == "test_value"

    def test_save_and_reload(self, config_manager, temp_config_file):
        """保存后重新加载"""
        config_manager.set("saved_key", "saved_value")
        config_manager.save(temp_config_file)
        # 用新实例加载
        ConfigManager._instance = None
        ConfigManager._config = None
        manager2 = ConfigManager(temp_config_file)
        assert manager2.get("saved_key") == "saved_value"


class TestConfigManagerSingleton:
    """单例测试"""

    def test_get_instance_returns_same(self):
        """同一实例"""
        ConfigManager._instance = None
        c1 = ConfigManager.get_instance()
        c2 = ConfigManager.get_instance()
        assert c1 is c2

    def test_reload_resets_instance(self):
        """reload 重置实例"""
        ConfigManager._instance = None
        c1 = ConfigManager.get_instance()
        ConfigManager.reload()
        c2 = ConfigManager.get_instance()
        assert c1 is not c2


class TestConfigManagerAPIKey:
    """API密钥测试"""

    def test_get_api_key_missing_env(self, config_manager):
        """环境变量不存在时返回None"""
        # 不设置环境变量
        result = config_manager.get_api_key("nonexistent_provider")
        assert result is None
