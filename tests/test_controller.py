import os
import sys
sys.path.append(os.path.abspath('../')) 

import unittest
from unittest.mock import MagicMock, patch
from controllers.schedule_controller import ScheduleController
from controllers.ticket_controller import TicketController
from controllers.user_controller import UserController
from database.db_connector import DatabaseConnector


class TestScheduleController(unittest.TestCase):
    @patch('requests.get')
    def test_search_train_stations_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"stations": ["Station A"]}
        mock_get.return_value = mock_response

        controller = ScheduleController()
        stations = controller.search_train_stations("Москва")
        self.assertIn("stations", stations)

    @patch('requests.get')
    def test_fetch_train_departures_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"threads": []}
        mock_get.return_value = mock_response

        controller = ScheduleController()
        departures = controller.fetch_train_departures("origin", "destination", "2025-01-01")
        self.assertIsInstance(departures, list)

class TestTicketController(unittest.TestCase):
    def setUp(self):
        self.mock_db_connector = MagicMock()  
        self.controller = TicketController(self.mock_db_connector)

    def test_book_ticket_success(self):
        passenger_data = MagicMock()
        train_info = MagicMock()
        seat_number = "A1"
        final_price = 100.0
        self.mock_db_connector.get_place_id_by_number.return_value = 1
        self.mock_db_connector.add_ticket.return_value = 1

        ticket_id = self.controller.book_ticket(passenger_data, train_info, seat_number, final_price)
        self.assertEqual(ticket_id, 1)

    def test_cancel_ticket_success(self):
        self.mock_db_connector.cancel_ticket.return_value = True

        self.controller.cancel_ticket(1)
        self.mock_db_connector.cancel_ticket.assert_called_once_with(1)

    def test_find_available_seats_success(self):
        train_id = "TRAIN_123"
        self.mock_db_connector.get_available_seats.return_value = ["A1", "B2"]

        seats = self.controller.find_available_seats(train_id)
        self.assertListEqual(seats, ["A1", "B2"])

    def test_load_tickets_no_tickets(self):
        self.mock_db_connector.get_all_tickets.return_value = []

        tickets = self.controller.load_tickets()
        self.assertListEqual(tickets, [])

    def test_update_ticket_success(self):
        ticket_id = 1
        updated_data = {"field": "value"}
        self.mock_db_connector.update_ticket.return_value = True  

        result = self.controller.update_ticket(ticket_id, updated_data)
        self.assertTrue(result)

    def test_check_discount_child(self):
        passenger_data = MagicMock()
        passenger_data.birthday = "2015-01-01"
        discount = self.controller.check_discount(passenger_data)
        self.assertEqual(discount, 0.15)

    def test_check_discount_senior(self):
        passenger_data = MagicMock()
        passenger_data.birthday = "1960-01-01"
        discount = self.controller.check_discount(passenger_data)
        self.assertEqual(discount, 0.10)

    def test_check_discount_adult(self):
        passenger_data = MagicMock()
        passenger_data.birthday = "1990-01-01"
        discount = self.controller.check_discount(passenger_data)
        self.assertEqual(discount, 0.0)


class TestUserController(unittest.TestCase):
    def setUp(self):
        self.mock_db_connector = MagicMock() 
        self.controller = UserController(self.mock_db_connector)

    def test_register_new_user_success(self):
        user = MagicMock()
        self.mock_db_connector.register_user.return_value = 1

        user_id = self.controller.register_new_user(user)
        self.assertEqual(user_id, 1)

    def test_login_user_success(self):
        self.mock_db_connector.authenticate_user.return_value = 1

        user_id = self.controller.login_user("test@example.com", "password_hash")
        self.assertEqual(user_id, 1)

    def test_update_user_success(self):
        user_id = 1
        updated_data = {"email": "new_email@example.com"}
        self.mock_db_connector.update_user.return_value = True

        result = self.controller.update_user(user_id, updated_data)
        self.assertTrue(result)

    def test_delete_user_success(self):
        user_id = 1
        self.mock_db_connector.delete_user.return_value = True

        result = self.controller.delete_user(user_id)
        self.assertTrue(result)

    def test_change_password_success(self):
        user_id = 1
        old_password_hash = "old_hash"
        new_password_hash = "new_hash"
        self.mock_db_connector.change_password.return_value = True

        result = self.controller.change_password(user_id, old_password_hash, new_password_hash)
        self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()