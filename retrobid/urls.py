from django.contrib import admin
from django.urls import path
from myapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('customerSignup/',views.customerSignup),
    path('sellerSignup/',views.sellerSignup),
    path('login/',views.login),

#---------------ADMIN----------------------------------------------------------------
    path('adminHome/',views.adminHome),
    path('adminFeedback/',views.adminFeedback),
    path('adminViewProduct/',views.adminViewProduct),
    path('approveProduct/',views.approveProduct),
    
    # customers
    path('customerList/',views.customerList),
    path('approveCustomer/',views.approveCustomer),
    path('deleteCustomer/',views.deleteCustomer),
    
    
    # seller
    path('sellerList/',views.sellerList),
    path('approveSeller/',views.approveSeller),
    path('deleteSeller/',views.deleteSeller),
    
    path('adminViewHistory/',views.adminViewHistory),


#---------------CUSTOMER----------------------------------------------------------------
    path('customerHome/',views.customerHome),
    path('customerFeedback/',views.customerFeedback),
    path('customerProfile/',views.customerProfile),
    path('updateCustomer/',views.updateCustomer),
    path('cusViewProducts/',views.cusViewProducts),
    path('placeBid/',views.placeBid),
    path('reply/',views.reply),
    path('cusBids/',views.cusBids),
    path('pay/',views.pay),
    path('payment/',views.payment),
    
    
    
    
#---------------SELLER----------------------------------------------------------------
    path('sellerHome/',views.sellerHome),
    path('sellerFeedback/',views.sellerFeedback),
    path('sellerProfile/',views.sellerProfile),
    path('updateSeller/',views.updateSeller),
    path('chat/',views.chat),
                                        #Products
    path('addProduct/',views.addProduct),
    path('viewProduct/',views.viewProduct),
    path('deleteProduct/',views.deleteProduct),
    path('viewBids/',views.viewBids),
    path('declare_winner/',views.declare_winner),
                                        #History
    path('bidHistory/',views.bidHistory),
                                        
]
