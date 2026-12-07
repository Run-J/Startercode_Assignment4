Feature: Movie Ticket Booking

Scenario 1: Successful booking
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking is successful
And 18 seats remain available

Scenario 2: Booking all available seats
Given a movie has 5 available seats
And a customer is 13 years old
When the customer books 5 tickets
Then the booking is successful
And 0 seats remain available

Scenario 3: Underage customer
Given a movie has 20 available seats
And a customer is 12 years old
When the customer books 1 ticket
Then the booking is rejected
And 20 seats remain available

Scenario 4: Invalid ticket quantity
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 0 tickets
Then the booking is rejected
And 20 seats remain available

Scenario 5: Insufficient seats
Given a movie has 5 available seats
And a customer is 25 years old
When the customer books 6 tickets
Then the booking is rejected
And 5 seats remain available

Scenario 6: Sold-out movie
Given a movie has 0 available seats
And a customer is 25 years old
When the customer books 1 ticket
Then the booking is rejected
And 0 seats remain available