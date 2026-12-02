from django.shortcuts import render

def home(request):
    shots = [
        {"img": "https://picsum.photos/seed/a1/400/300", "designer": "Alex Morgan", "likes": 245},
        {"img": "https://picsum.photos/seed/b2/400/300", "designer": "Priya Nair", "likes": 312},
        {"img": "https://picsum.photos/seed/c3/400/300", "designer": "Sam Carter", "likes": 189},
        {"img": "https://picsum.photos/seed/d4/400/300", "designer": "Lena Fischer", "likes": 421},
        {"img": "https://picsum.photos/seed/e5/400/300", "designer": "Ravi Kumar", "likes": 158},
        {"img": "https://picsum.photos/seed/f6/400/300", "designer": "Mia Chen", "likes": 276},
    ]
    return render(request, 'dribbbleapp/index.html', {'shots': shots})