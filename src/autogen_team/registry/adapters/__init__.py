"""Registry Adapters."""

from .mlflow_adapter import (
    Alias,
    CustomLoader,
    CustomSaver,
    Info,
    Loader,
    LoaderKind,
    MlflowRegister,
    Register,
    RegisterKind,
    Saver,
    SaverKind,
    Version,
    uri_for_model_alias,
    uri_for_model_alias_or_version,
    uri_for_model_version,
)

__all__ = [
    "Alias",
    "CustomLoader",
    "CustomSaver",
    "Info",
    "Loader",
    "LoaderKind",
    "MlflowRegister",
    "Register",
    "RegisterKind",
    "Saver",
    "SaverKind",
    "Version",
    "uri_for_model_alias",
    "uri_for_model_alias_or_version",
    "uri_for_model_version",
]
