# 🎨 PhotoGen - AI Image Generator

A simple and elegant Django-based web application that generates stunning AI images using state-of-the-art models from Hugging Face.

## ✨ Features

- **🖼️ AI Image Generation**: Create beautiful images using FLUX.1-schnell model
- **�️ Modern Web Gallery**: View and manage all generated images in a responsive grid
- **💾 Persistent Storage**: All generated images are saved to your database
- **⚡ Fast & Simple**: Clean interface focused on image generation
- **� Responsive Design**: Works perfectly on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Hugging Face API key (free account)

### Installation

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd PhotoGen
```

2. **Create virtual environment**

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
   Create a `.env` file in the project root:

```env
HF_API_KEY=your_hugging_face_api_key_here
HF_IMAGE_MODEL=black-forest-labs/FLUX.1-schnell
```

5. **Run database migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Start the development server**

```bash
python manage.py runserver
```

7. **Open your browser**
   Navigate to `http://127.0.0.1:8000/`

## 🔧 Configuration

### Hugging Face API Key

1. Visit [Hugging Face](https://huggingface.co/)
2. Create a free account
3. Go to Settings > Access Tokens
4. Create a new token with "Read" permissions
5. Add it to your `.env` file

### Model Configuration

You can customize the AI model in your `.env` file:

- **Image Generation**: `black-forest-labs/FLUX.1-schnell` (recommended, fast and high-quality)
- **Alternative Models**: `stabilityai/stable-diffusion-2`, `runwayml/stable-diffusion-v1-5`

## 📁 Project Structure

```
PhotoGen/
├── Gallery/                 # Main Django app
│   ├── models.py           # Database models
│   ├── views.py            # Application logic
│   ├── urls.py             # URL routing
│   └── templates/          # HTML templates
├── PhotoGen/               # Django project settings
│   ├── settings.py         # Configuration
│   └── urls.py             # Main URL routing
├── media/                  # Generated content storage
│   └── artworks/           # Generated images
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── .env                    # Environment variables (create this)
```

## 🎯 Usage

1. **Enter a Prompt**: Describe the image you want to create (e.g., "a peaceful sunset over mountains")
2. **Generate**: Click the "Generate Image" button and wait for the AI to work
3. **View Gallery**: Browse all your created images in the responsive gallery below
4. **Enjoy**: Share your AI-generated masterpieces!

## 🔍 Troubleshooting

### Common Issues

**404 API Errors**:

- Check your Hugging Face API key
- Verify model names in `.env` file
- Some models may not be available through the Inference API

**No Images Generated**:

- Ensure FLUX.1-schnell model is accessible
- Check internet connection
- Verify API key permissions
- Try a simpler prompt first (e.g., "a red car")

### Debug Mode

Enable Django's debug mode in `settings.py` for development:

```python
DEBUG = True
```

## 🚀 Deployment

### Environment Variables for Production

```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### Recommended Production Setup

- Use PostgreSQL instead of SQLite
- Set up proper static file serving
- Use a WSGI server like Gunicorn
- Consider using Docker for containerization

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Hugging Face](https://huggingface.co/) for AI model hosting
- [Django](https://www.djangoproject.com/) for the web framework
- [FLUX.1](https://huggingface.co/black-forest-labs/FLUX.1-schnell) for image generation
- [MusicGen](https://github.com/facebookresearch/audiocraft) for music generation

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Look through existing GitHub issues
3. Create a new issue with detailed information about your problem

---

**Happy Creating! 🎨✨**
