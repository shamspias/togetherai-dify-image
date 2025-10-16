from typing import Any, Generator
from base64 import b64decode
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin import Tool


class TogetherAIImageTool(Tool):
    """
    Together AI image generation tool using FLUX.1 models.
    """

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        """
        Invoke the tool to generate images.
        """
        try:
            from together import Together

            # Get API key from credentials
            api_key = self.runtime.credentials.get("api_key", "")
            if not api_key:
                yield self.create_text_message("API key is required.")
                return

            # Initialize Together client
            client = Together(api_key=api_key)

            # Get parameters
            prompt = tool_parameters.get("prompt", "")
            model = tool_parameters.get("model", "black-forest-labs/FLUX.1-schnell")
            steps = tool_parameters.get("steps", 10)
            n = tool_parameters.get("n", 1)
            width = tool_parameters.get("width", 1024)
            height = tool_parameters.get("height", 1024)
            seed = tool_parameters.get("seed", 0)

            if not prompt:
                yield self.create_text_message("Prompt is required.")
                return

            # Prepare generation parameters
            gen_params = {
                "prompt": prompt,
                "model": model,
                "steps": steps,
                "n": n,
                "width": width,
                "height": height,
            }

            # Add seed if not 0 (random)
            if seed > 0:
                gen_params["seed"] = seed

            # Generate images
            response = client.images.generate(**gen_params)

            # Process and yield each generated image
            for i, image_data in enumerate(response.data):
                if hasattr(image_data, 'b64_json') and image_data.b64_json:
                    # Decode base64 image
                    image_bytes = b64decode(image_data.b64_json)

                    # Create blob message for the image
                    yield self.create_blob_message(
                        blob=image_bytes,
                        meta={"mime_type": "image/png"}
                    )
                elif hasattr(image_data, 'url') and image_data.url:
                    # If URL is provided instead of b64
                    yield self.create_text_message(f"Image {i + 1} URL: {image_data.url}")

        except ImportError:
            yield self.create_text_message(
                "Together AI SDK is not installed. Please install it using: pip install together")
        except Exception as e:
            yield self.create_text_message(f"Error generating image: {str(e)}")
