from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Booking
from flights.models import Flight

# Create your views here.

@login_required(login_url='login')
def book_flight(request,flight_id):
    flight = get_object_or_404(Flight , id = flight_id)
    booked = Booking.objects.filter(flight=flight).values_list('seat_number',flat=True)
    all_seats = []
    for row in range(1,11):
        for letter in ['A','B','C','D','E','F']:
            all_seats.append(str(row)+letter)
    avail_seats = []
    for seat in all_seats:
            if seat not in booked:
                 avail_seats.append(seat)
 
    if request.method == 'POST':
        a = request.POST['pname']
        b = request.POST['snum']
  
        # check whether this seat is already booked
        # seat_exist = Booking.objects.filter(flight=flight,seat_number=b).exists()
        # print(seat_exist)
        # if seat_exist:
        #     return render(request,'booking.html',{'error':'This seat is already bookeed , select another seat'})

        # #get all the seats booked for one particular flight
        

        b = Booking.objects.create(
            user = request.user,
            flight = flight,
            passenger_name = a,
            seat_number = b
        )
        return redirect(request,'confirm.html',{'key':b})
    return render(request,'booking.html',{'data':flight,'available':avail_seats})

def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request,'mybook.html',{'data':bookings})

@login_required(login_url='login')
def cancel(request,id):
    b_f = get_object_or_404(Booking,id=id,user=request.user)
    if request.method == 'POST':
        b_f.delete()
        return redirect(my_bookings)
    return redirect(my_bookings)