from django.shortcuts import render


def welcome(request):
    # Video épico de partículas (puedes cambiar esta URL después)
    video_url = "https://assets.mixkit.co/videos/preview/mixkit-digital-animation-of-blue-and-purple-particles-20888-large.mp4"
    return render(request, 'opening/welcome.html', {'video_url': video_url})
