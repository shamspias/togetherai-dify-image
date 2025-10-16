from typing import Any
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class TogetherAIToolProvider(ToolProvider):
    """
    Together AI image generation tool provider.
    """

    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """
        Validate the credentials by attempting to initialize the Together client.
        """
        try:
            from together import Together

            api_key = credentials.get("api_key", "")
            if not api_key:
                raise ToolProviderCredentialValidationError("API key is required.")

            # Test the API key by initializing the client
            client = Together(api_key=api_key)

            # Try to list models to validate the API key
            try:
                # This will raise an error if the API key is invalid
                models = client.models.list()
                if not models:
                    raise ToolProviderCredentialValidationError("Failed to validate API key.")
            except Exception as e:
                raise ToolProviderCredentialValidationError(f"Invalid API key: {str(e)}")

        except ImportError:
            raise ToolProviderCredentialValidationError("Together AI SDK is not installed.")
        except Exception as e:
            raise ToolProviderCredentialValidationError(f"Credential validation failed: {str(e)}")
