class WarehouseError(Exception): """Base error."""
class ConfigError(WarehouseError): """Invalid configuration."""
