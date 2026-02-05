# Together AI Image Generator Plugin for Dify

![Version](https://img.shields.io/badge/version-0.0.1-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![Platform](https://img.shields.io/badge/platform-Dify-purple.svg)

**Generate high-quality images from text using FLUX.1 models powered by Together AI**

[English](#english) • [বাংলা](#বাংলা) • [Русский](#русский) • [Português](#português)

---

## English

### Overview

Together AI Image Generator Plugin brings powerful FLUX.1 AI models to Dify. Generate stunning images from text
descriptions with state-of-the-art AI technology.

### Features

- 🎨 **8 FLUX.1 Models** - From free to pro quality
- ⚡ **Fast Generation** - Get images in seconds
- 🆓 **Free Option Available** - Test with FLUX.1 Schnell Free
- 🎯 **Full Control** - Adjust steps, size, and seed
- 🖼️ **Batch Generation** - Create up to 4 images at once
- 🌍 **Multi-language Support** - 6 languages supported

### Quick Start

#### 1. Get API Key

Visit [Together AI](https://api.together.xyz/settings/api-keys) and create your free API key.

#### 2. Install Plugin

1. Go to **Tools** → **Plugin Management** in Dify
2. Search for **"Together AI Image"**
3. Click **Install**

#### 3. Configure

1. Navigate to **Tools** → **Together AI Image** → **Authorize**
2. Enter your API key
3. Click **Save**

### Usage

Simply add the tool to your workflow or agent and start generating images!

**Example Prompts:**

- "A beautiful sunset over mountains"
- "Portrait of a cyberpunk character"
- "Abstract art with vibrant colors"

### Available Models

| Model               | Speed | Quality | Price  |
|---------------------|-------|---------|--------|
| FLUX.1 Schnell Free | ⚡⚡⚡   | ⭐⭐      | Free   |
| FLUX.1 Schnell      | ⚡⚡⚡   | ⭐⭐⭐     | $0.003 |
| FLUX.1 Dev          | ⚡⚡    | ⭐⭐⭐⭐    | $0.025 |
| FLUX.1 Pro          | ⚡     | ⭐⭐⭐⭐⭐   | $0.050 |

### Parameters

- **Prompt**: Text description of your image
- **Model**: Choose from 8 FLUX.1 variants
- **Steps**: 4-50 (more = better quality)
- **Width/Height**: 256-2048 pixels
- **Number of Images**: 1-4 images
- **Seed**: For reproducible results

### Support

- **Email**: info@shamspias.com
- **GitHub**: [Report Issues](https://github.com/shamspias/togetherai-dify-image)
- **Documentation**: [Together AI Docs](https://docs.together.ai/)

---

## বাংলা

### সংক্ষিপ্ত বিবরণ

Together AI Image Generator Plugin Dify-তে শক্তিশালী FLUX.1 AI মডেল নিয়ে আসে। অত্যাধুনিক AI প্রযুক্তি দিয়ে টেক্সট
বর্ণনা থেকে অসাধারণ ছবি তৈরি করুন।

### বৈশিষ্ট্য

- 🎨 **8টি FLUX.1 মডেল** - ফ্রি থেকে প্রো মানের
- ⚡ **দ্রুত জেনারেশন** - সেকেন্ডে ইমেজ পান
- 🆓 **ফ্রি অপশন** - FLUX.1 Schnell Free দিয়ে পরীক্ষা করুন
- 🎯 **সম্পূর্ণ নিয়ন্ত্রণ** - স্টেপ, সাইজ এবং সিড সামঞ্জস্য করুন
- 🖼️ **ব্যাচ জেনারেশন** - একসাথে 4টি ইমেজ তৈরি করুন

### দ্রুত শুরু

1. [Together AI](https://api.together.xyz/settings/api-keys) থেকে API কী নিন
2. Dify-তে প্লাগইন ইনস্টল করুন
3. API কী দিয়ে কনফিগার করুন

---

## Русский

### Обзор

Together AI Image Generator Plugin приносит мощные модели FLUX.1 AI в Dify. Создавайте потрясающие изображения из
текстовых описаний с помощью передовых технологий AI.

### Возможности

- 🎨 **8 моделей FLUX.1** - От бесплатных до профессиональных
- ⚡ **Быстрая генерация** - Получите изображения за секунды
- 🆓 **Бесплатная опция** - Тестируйте с FLUX.1 Schnell Free
- 🎯 **Полный контроль** - Настройка шагов, размера и seed
- 🖼️ **Пакетная генерация** - Создавайте до 4 изображений за раз

### Быстрый старт

1. Получите API ключ на [Together AI](https://api.together.xyz/settings/api-keys)
2. Установите плагин в Dify
3. Настройте с помощью API ключа

---

## Português

### Visão Geral

O Together AI Image Generator Plugin traz poderosos modelos FLUX.1 AI para o Dify. Gere imagens impressionantes a partir
de descrições de texto com tecnologia AI de ponta.

### Recursos

- 🎨 **8 Modelos FLUX.1** - De gratuito a qualidade profissional
- ⚡ **Geração Rápida** - Obtenha imagens em segundos
- 🆓 **Opção Gratuita** - Teste com FLUX.1 Schnell Free
- 🎯 **Controle Total** - Ajuste passos, tamanho e seed
- 🖼️ **Geração em Lote** - Crie até 4 imagens de uma vez

### Início Rápido

1. Obtenha a chave API no [Together AI](https://api.together.xyz/settings/api-keys)
2. Instale o plugin no Dify
3. Configure com a chave API

---

## Technical Details

### Installation

```bash
# Clone repository
git clone https://github.com/shamspias/togetherai-dify-image

cd togetherai-dify-image

# Install dependencies
pip install -r requirements.txt

# Package plugin
dify plugin package .
```

### Configuration

The plugin requires:

- Together AI API key
- Python 3.12
- dify_plugin==0.5.0
- together>=1.5.26

### Privacy & Security

See [PRIVACY.md](PRIVACY.md) for detailed privacy policy.

Key points:

- No data collection beyond generation requests
- Images not stored permanently
- API keys encrypted
- Secure HTTPS communication
- Compliant with GDPR & CCPA

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Credits

- **Together AI** - For API and FLUX.1 models
- **Black Forest Labs** - For FLUX.1 model family
- **Dify Team** - For the AI platform
