from abc import ABC, abstractmethod
from typing import Dict, Type, List
import importlib
import pkgutil
import inspect
import logging

logger = logging.getLogger(__name__)

class Plugin(ABC):
    """Abstract base class for all plugins."""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Unique name of the plugin."""
        pass
    
    @abstractmethod
    def register(self, app):
        """Register the plugin with the FastAPI app."""
        pass

class PluginManager:
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
        
    def load_plugins(self, package_path: str = "app.plugins"):
        """
        Dynamically load plugins from the given package path.
        """
        try:
            module = importlib.import_module(package_path)
            # Iterate through all modules in the package
            for _, name, _ in pkgutil.iter_modules(module.__path__):
                full_module_name = f"{package_path}.{name}"
                logger.info(f"Loading plugin module: {full_module_name}")
                plugin_module = importlib.import_module(full_module_name)
                
                # Find Plugin subclasses
                for attribute_name in dir(plugin_module):
                    attribute = getattr(plugin_module, attribute_name)
                    if (isinstance(attribute, type) and 
                        issubclass(attribute, Plugin) and 
                        attribute is not Plugin):
                        
                        self.register_plugin(attribute())
        except Exception as e:
            logger.error(f"Error loading plugins: {e}")
        
    def register_plugin(self, plugin: Plugin):
        if plugin.name in self.plugins:
            logger.warning(f"Plugin {plugin.name} already registered. Overwriting.")
        self.plugins[plugin.name] = plugin
        logger.info(f"Registered plugin: {plugin.name}")

    def setup_plugins(self, app):
        for name, plugin in self.plugins.items():
            logger.info(f"Setting up plugin: {name}")
            plugin.register(app)

    async def run_hook(self, hook_name: str, *args, **kwargs):
        """Run a hook on all registered plugins."""
        for name, plugin in self.plugins.items():
            if hasattr(plugin, hook_name):
                method = getattr(plugin, hook_name)
                if inspect.iscoroutinefunction(method):
                    await method(*args, **kwargs)
                else:
                    method(*args, **kwargs)

plugin_manager = PluginManager()
