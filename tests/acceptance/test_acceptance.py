from drivers.booking_driver import BookingDriver


def test_successful_booking():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("RJ", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.is_booking_successful()
    assert driver.get_remaining_seats() == 18


def test_booking_all_available_seats():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 5)
    driver.create_customer("RJ", 13)

    # When
    driver.book_tickets(5)

    # Then
    assert driver.is_booking_successful()
    assert driver.get_remaining_seats() == 0


def test_underage_customer():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("RJ", 12)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_booking_message() == "Customer does not meet age requirement"
    assert driver.get_remaining_seats() == 20


def test_invalid_ticket_quantity():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("RJ", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_booking_message() == "Invalid ticket quantity"
    assert driver.get_remaining_seats() == 20


def test_insufficient_seats():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 5)
    driver.create_customer("RJ", 25)

    # When
    driver.book_tickets(6)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_booking_message() == "Not enough seats available"
    assert driver.get_remaining_seats() == 5


def test_sold_out_movie():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 0)
    driver.create_customer("RJ", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_booking_message() == "Movie sold out"
    assert driver.get_remaining_seats() == 0