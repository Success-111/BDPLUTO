from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

# Create your views here.
def contactPage(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")   
            return redirect('contact_page')  # Redirect to a success page or the same page
        else:
            messages.error(request, "There was an error submitting the form. Please check the details and try again.")
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})
