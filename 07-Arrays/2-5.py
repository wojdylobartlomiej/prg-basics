# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
   i=0
   for row in seats:
      for item in row:
         i+=1
         
   return i

def seats_available(seats):
   value=0
   for row in seats:
      for item in row:
         if item=="A":
            value+=1
   return value

def seats_booked(seats):
   value=0
   for row in seats:
      for item in row:
         if item=="B":
            value+=1
   return value

def seat_status(seats, row, place):
   rzad=row-1
   miejsce=place-1
   if seats[rzad][miejsce]=="A":
        result="wolne"
   elif seats[rzad][miejsce]=="B":
        result="zajete"

   return result

print('CINEMA INFORMATION TABLE')
print('Total seats:',seats_total(cinema_seats))
print('Seats available:',seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats, 1, 1))
print('Seat in row 5, place 5:', seat_status(cinema_seats, 5, 5))
print('Seat in row 3, place 5:', seat_status(cinema_seats, 3, 5))