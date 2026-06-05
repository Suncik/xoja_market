import json
from django.shortcuts import render  
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt  
from .models import Category, Product, Order, OrderItem



def index_view(request):
  
    categories = Category.objects.all()
    
   
    products = Product.objects.filter(is_available=True)
    
 
    return render(request, 'market/index.html', {
        'categories': categories,
        'products': products  
    })



def get_products_api(request):
    category_slug = request.GET.get('category', 'all')
    search_query = request.GET.get('search', '')

   
    products = Product.objects.filter(is_available=True)

  
    if category_slug != 'all':
        products = products.filter(category__slug=category_slug)
    
  
    if search_query:
        products = products.filter(name__icontains=search_query)

    product_list = []   
    for p in products:   
        product_list.append({
            'id': p.id,
            'name': p.name,
            'category': p.category.slug,
            'price': float(p.price),
            'unit': p.unit,
            'icon': p.icon,
            'color': p.category.bg_color,
        })
        
    return JsonResponse(product_list, safe=False)



@csrf_exempt
def create_order_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
           
            order = Order.objects.create(
                customer_name=data.get('name'),
                phone=data.get('phone'),
                address=data.get('address', ''),
                delivery_type=data.get('delivery_type', 'delivery'),
                comment=data.get('comment', ''),
                total_amount=data.get('total_amount', 0)
            )
            
       
            cart_data = data.get('cart', {})  
            
            for prod_id, quantity in cart_data.items():
                try:
                    product = Product.objects.get(id=int(prod_id))
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        price=product.price, 
                        quantity=int(quantity)
                    )
                except Product.DoesNotExist:
                    continue 
            
            return JsonResponse({
                'status': 'success', 
                'message': 'Buyurtma muvaffaqiyatli qabul qilindi!',
                'order_id': order.id
            }, status=201)
            
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
            
    return JsonResponse({'status': 'error', 'message': 'Faqat POST so\'rovlar qabul qilinadi'}, status=405)