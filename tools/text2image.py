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
            image_loras = tool_parameters.get("image_loras", "")
            condition_image = tool_parameters.get("condition_image", "")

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

            # Handle LoRA models - require image_loras parameter
            if "lora" in model.lower():
                if not image_loras:
                    yield self.create_text_message(
                        "LoRA models require 'image_loras' parameter. "
                        "Please provide LoRA specifications (e.g., 'my-lora:0.8'). "
                        "If you don't have a specific LoRA, try using FLUX.1 Dev instead."
                    )
                    return
                # Parse image_loras - expect format like "lora_name:weight"
                # Convert to array format that Together AI expects
                loras = []
                for lora_spec in image_loras.split(","):
                    lora_spec = lora_spec.strip()
                    if ":" in lora_spec:
                        name, weight = lora_spec.split(":", 1)
                        loras.append({"path": name.strip(), "scale": float(weight.strip())})
                    else:
                        loras.append({"path": lora_spec, "scale": 1.0})
                gen_params["image_loras"] = loras

            # Handle Kontext models - require condition_image parameter
            if "kontext" in model.lower():
                if not condition_image:
                    yield self.create_text_message(
                        "Kontext models require 'condition_image' parameter. "
                        "Please provide a reference image URL. "
                        "If you don't have a reference image, try using FLUX.1 Dev or FLUX.1 Pro instead."
                    )
                    return
                gen_params["condition_image"] = condition_image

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
            error_message = str(e)

            # Provide helpful error messages for common issues
            if "image_loras" in error_message:
                yield self.create_text_message(
                    f"LoRA parameter error: {error_message}\n\n"
                    "Please provide image_loras parameter for LoRA models, or use a different model like FLUX.1 Dev."
                )
            elif "condition_image" in error_message:
                yield self.create_text_message(
                    f"Kontext model error: {error_message}\n\n"
                    "Please provide condition_image URL for Kontext models, or use a different model like FLUX.1 Pro."
                )
            else:
                yield self.create_text_message(f"Error generating image: {error_message}")
