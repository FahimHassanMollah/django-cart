from .models import Category


def menu_links(request):
    """
    Context processor to make category list available across all templates.
    Returns a dictionary with 'links' containing all categories.
    """
    links = Category.objects.all()
    return {'category_links': links}  # More common way to write it
