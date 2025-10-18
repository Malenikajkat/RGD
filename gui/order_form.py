from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
import uuid
import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import logging

from controllers.ticket_controller import TicketController
from models.ticket_model import PassengerData, TrainInfo
from database.db_connector import DatabaseConnector

# Основные константы и коэффициенты

COEF_WAGON = {
    "СВ": 2.5,
    "Купе": 1.5,
    "Плацкарт": 1
}

TIME_FACTOR = {
    "weekdays": 1,
    "weekends": 1.2,
    "holidays": 1.5
}

INSURANCE_COST = 200
DISCOUNTS = {
    "Child": 0.2,
    "Student": 0.15,
    "Pensioner": 0.1,
    "Disabled": 0.3
}

OCCUPIED_PLACES = {}

LINEN_FEE = {
    "Плацкарт": 232.60,
    "Купе": 256,     
    "Купе_фирменный": 379, 
    "СВ": 474,      
    "СВ_фирменный": 592,    
    "Люкс": 1186    
}

LOST_TICKET_FEE = 376.60
REISSUE_TICKET_FEE = 222.70
REFUND_TICKET_FEE = 3.20

GROUP_RESERVATION_CHILDREN = 134.30
GROUP_RESERVATION_ADULTS = 537.10
RESERVATION_BY_PHONE = 537.10

BAGGAGE_REFUND_FEE = 303.00
CHANGE_PERSONAL_DATA_FEE = 200.00
EXTRA_HAND_LUGGAGE_FEE_PERCENT = 0.25

BAGGAGE_COACH_FEES = {
    ("до 500 км", "≤75 кг"): (120, 170),
    ("500-1500 км", "≤75 кг"): (170, 270),
    ("1500-5000 км", "≤75 кг"): (270, 660),
    ("5000-10000 км", "≤75 кг"): (660, 1200)
}

ANIMAL_TRANSPORT_FEES = {
    "До 1000 км": 427,
    "1000-2000 км": 854,
    "2000-3000 км": 1281,
    "3000-4000 км": 1708,
    "4000-5000 км": 2135,
    "5000+ км": 5073
}

class OrderForm(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Бронирование билетов")
        self.resize(800, 600)

        scroll_area = QScrollArea()
        scroll_widget = QWidget()
        scroll_area.setWidget(scroll_widget)
        scroll_area.setWidgetResizable(True)
        layout = QGridLayout(scroll_widget)

        # Маршрут
        route_groupbox = QGroupBox("Маршрут")
        route_layout = QGridLayout()
        self.departure_station_label = QLabel("Станция отправления:")
        self.departure_station_input = QLineEdit()
        route_layout.addWidget(self.departure_station_label, 0, 0)
        route_layout.addWidget(self.departure_station_input, 0, 1)
        
        self.arrival_station_label = QLabel("Станция прибытия:")
        self.arrival_station_input = QLineEdit()
        route_layout.addWidget(self.arrival_station_label, 1, 0)
        route_layout.addWidget(self.arrival_station_input, 1, 1)
        route_groupbox.setLayout(route_layout)
        layout.addWidget(route_groupbox, 0, 0, 1, 2)

        # Персональные данные
        personal_groupbox = QGroupBox("Персональные данные")
        personal_layout = QGridLayout()
        self.surname_label = QLabel("Фамилия:")
        self.surname_input = QLineEdit()
        personal_layout.addWidget(self.surname_label, 0, 0)
        personal_layout.addWidget(self.surname_input, 0, 1)
        
        self.name_label = QLabel("Имя:")
        self.name_input = QLineEdit()
        personal_layout.addWidget(self.name_label, 1, 0)
        personal_layout.addWidget(self.name_input, 1, 1)

        self.patronymic_label = QLabel("Отчество:")
        self.patronymic_input = QLineEdit()
        self.patronymic_input.hide() 
        personal_layout.addWidget(self.patronymic_label, 2, 0)
        personal_layout.addWidget(self.patronymic_input, 2, 1)

        self.has_patronymic_checkbox = QCheckBox("Есть отчество?")
        self.has_patronymic_checkbox.stateChanged.connect(self.toggle_patronymic_field)
        personal_layout.addWidget(self.has_patronymic_checkbox, 3, 0, 1, 2)

        gender_groupbox = QGroupBox("Пол")
        gender_layout = QVBoxLayout()
        self.male_radio = QRadioButton("Мужской")
        self.female_radio = QRadioButton("Женский")
        gender_layout.addWidget(self.male_radio)
        gender_layout.addWidget(self.female_radio)
        gender_groupbox.setLayout(gender_layout)
        personal_layout.addWidget(gender_groupbox, 4, 0, 1, 2)
        
        self.birthday_label = QLabel("Дата рождения:")
        self.birthday_edit = QDateTimeEdit()
        self.birthday_edit.setCalendarPopup(True)
        self.birthday_edit.setDisplayFormat("dd-MM-yyyy")
        personal_layout.addWidget(self.birthday_label, 5, 0)
        personal_layout.addWidget(self.birthday_edit, 5, 1)

        document_groupbox = QGroupBox("Документ")
        document_layout = QGridLayout()
        self.document_series_label = QLabel("Серия документа:")
        self.document_series_input = QLineEdit()  
        document_layout.addWidget(self.document_series_label, 0, 0)
        document_layout.addWidget(self.document_series_input, 0, 1)
        
        self.document_number_label = QLabel("Номер документа:")
        self.document_number_input = QLineEdit()
        document_layout.addWidget(self.document_number_label, 1, 0)
        document_layout.addWidget(self.document_number_input, 1, 1)
        document_groupbox.setLayout(document_layout)
        personal_layout.addWidget(document_groupbox, 6, 0, 1, 2)

        countries = ["РФ"] + sorted([
            "Афганистан", "Албания", "Алжир", "Андорра", "Ангола", "Антигуа и Барбуда", "Аргентина", "Армения", "Австралия", "Австрия", "Азербайджан", "Багамы", "Бахрейн", "Бангладеш", "Барбадос", "Белоруссия", "Бельгия", "Бенин", "Болгария", "Бурунди", "Бутан", "Боливия", "Босния и Герцеговина", "Ботсвана", "Бразилия", "Бруней-Даруссалам", "Буркина-Фасо", "Кабо-Верде", "Камерун", "Канада", "Центральноафриканская Республика", "Чад", "Чили", "Китай", "Колумбия", "Коморские Острова", "Республика Конго", "Демократическая Республика Конго", "Коста-Рика", "Хорватия", "Куба", "Кипр", "Чехия", "Дания", "Джибути", "Доминика", "Доминиканская Республика", "Эквадор", "Египет", "Сальвадор", "Экваториальная Гвинея", "Эритрея", "Эстония", "Эфиопия", "Фарерские острова", "Фиджи", "Финляндия", "Франция", "Габон", "Гамбия", "Грузия", "Германия", "Гана", "Греция", "Гренада", "Гватемала", "Гвинея", "Гвинея-Бисау", "Гайана", "Гаити", "Святейший престол (Ватикан)", "Гондурас", "Венгрия", "Исландия", "Индия", "Индонезия", "Иран", "Ирак", "Ирландия", "Израиль", "Италия", "Ямайка", "Япония", "Иордания", "Казахстан", "Кения", "Киргизия", "Кирибати", "Северная Корея", "Южная Корея", "Косово", "Кувейт", "Кыргызстан", "Лаос", "Латвия", "Ливан", "Лесото", "Либерия", "Ливия", "Лихтенштейн", "Литва", "Люксембург", "Македония", "Мадагаскар", "Малави", "Малайзия", "Мальдивы", "Мали", "Мальта", "Маршалловы Острова", "Мавритания", "Маврикий", "Мексика", "Микронезия", "Молдова", "Монако", "Монголия", "Черногория", "Марокко", "Мозамбик", "Мьянма", "Намибия", "Непал", "Нидерланды", "Новая Зеландия", "Никарагуа", "Нигер", "Нигерия", "Северная Македония", "Норвегия", "Оман", "Пакистан", "Палау", "Государство Палестина", "Панама", "Папуа-Новая Гвинея", "Парагвай", "Перу", "Филиппины", "Польша", "Португалия", "Катар", "Реюньон", "Румыния", "Российская Федерация", "Руанда", "Сан-Марино", "Саудовская Аравия", "Сенегал", "Сербия", "Сейшельские Острова", "Сьерра-Леоне", "Сингапур", "Словакия", "Словения", "Соломоновы Острова", "Сомали", "Южная Африка", "Испания", "Шри-Ланка", "Судан", "Суринам", "Швеция", "Швейцария", "Сирийская Арабская Республика", "Тайвань", "Таиланд", "Восточный Тимор", "Того", "Тонга", "Тринидад и Тобаго", "Тунис", "Турция", "Туркменистан", "Тувалу", "Уганда", "Украина", "Объединенные Арабские Эмираты", "Великобритания", "США", "Уругвай", "Узбекистан", "Вануату", "Венесуэла", "Вьетнам", "Йемен", "Замбия", "Зимбабве"
        ])
        self.citizenship_label = QLabel("Гражданство:")
        self.citizenship_combo = QComboBox()
        self.citizenship_combo.addItems(countries)
        personal_layout.addWidget(self.citizenship_label, 7, 0)
        personal_layout.addWidget(self.citizenship_combo, 7, 1)
        personal_groupbox.setLayout(personal_layout)
        layout.addWidget(personal_groupbox, 1, 0, 1, 2)

        # Поезд и вагон
        train_groupbox = QGroupBox("Поезд и вагон")
        train_layout = QGridLayout()
        self.train_name_label = QLabel("Поезд:")
        self.train_name_input = QLineEdit()
        train_layout.addWidget(self.train_name_label, 0, 0)
        train_layout.addWidget(self.train_name_input, 0, 1)
        
        self.carriage_type_label = QLabel("Тип вагона:")
        self.carriage_type_combo = QComboBox()
        self.carriage_type_combo.addItems(["СВ", "Купе", "Плацкарт"])
        self.carriage_type_combo.currentIndexChanged.connect(self.update_place_numbers)  
        train_layout.addWidget(self.carriage_type_label, 1, 0)
        train_layout.addWidget(self.carriage_type_combo, 1, 1)
        
        self.carriage_number_label = QLabel("Номер вагона:")
        self.carriage_number_input = QLineEdit()
        train_layout.addWidget(self.carriage_number_label, 2, 0)
        train_layout.addWidget(self.carriage_number_input, 2, 1)

        self.place_number_label = QLabel("Номер места:")
        self.place_number_input = QComboBox()
        train_layout.addWidget(self.place_number_label, 3, 0)
        train_layout.addWidget(self.place_number_input, 3, 1)
        train_groupbox.setLayout(train_layout)
        layout.addWidget(train_groupbox, 3, 0, 1, 2)

        # Время движения
        datetime_groupbox = QGroupBox("Время движения")
        datetime_layout = QGridLayout()
        self.departure_date_label = QLabel("Дата отправления:")
        self.departure_date_edit = QDateEdit()
        self.departure_date_edit.setCalendarPopup(True)
        datetime_layout.addWidget(self.departure_date_label, 0, 0)
        datetime_layout.addWidget(self.departure_date_edit, 0, 1)
        
        self.departure_time_label = QLabel("Время отправления:")
        self.departure_time_edit = QTimeEdit()
        datetime_layout.addWidget(self.departure_time_label, 1, 0)
        datetime_layout.addWidget(self.departure_time_edit, 1, 1)
        
        self.arrival_date_label = QLabel("Дата прибытия:")
        self.arrival_date_edit = QDateEdit()
        self.arrival_date_edit.setCalendarPopup(True)
        datetime_layout.addWidget(self.arrival_date_label, 2, 0)
        datetime_layout.addWidget(self.arrival_date_edit, 2, 1)
        
        self.arrival_time_label = QLabel("Время прибытия:")
        self.arrival_time_edit = QTimeEdit()
        datetime_layout.addWidget(self.arrival_time_label, 3, 0)
        datetime_layout.addWidget(self.arrival_time_edit, 3, 1)
        datetime_groupbox.setLayout(datetime_layout)
        layout.addWidget(datetime_groupbox, 4, 0, 1, 2)

        # Дополнительные услуги
        services_groupbox = QGroupBox("Дополнительные услуги")
        services_layout = QHBoxLayout()
        self.linen_checkbox = QCheckBox("Комплект постельного белья")
        self.animal_checkbox = QCheckBox("Провоз животного")
        self.baggage_checkbox = QCheckBox("Провоз багажа")
        services_layout.addWidget(self.linen_checkbox)
        services_layout.addWidget(self.animal_checkbox)
        services_layout.addWidget(self.baggage_checkbox)
        services_groupbox.setLayout(services_layout)
        layout.addWidget(services_groupbox, 5, 0, 1, 2)

        # Льготы
        privilege_groupbox = QGroupBox("Льготы")
        privilege_layout = QVBoxLayout()
        self.privilege_none_radio = QRadioButton("Нет льготы")
        self.privilege_child_radio = QRadioButton("Ребенок")
        self.privilege_student_radio = QRadioButton("Студент")
        self.privilege_pensioner_radio = QRadioButton("Пенсионер")
        self.privilege_disabled_radio = QRadioButton("Инвалид")
        privilege_layout.addWidget(self.privilege_none_radio)
        privilege_layout.addWidget(self.privilege_child_radio)
        privilege_layout.addWidget(self.privilege_student_radio)
        privilege_layout.addWidget(self.privilege_pensioner_radio)
        privilege_layout.addWidget(self.privilege_disabled_radio)
        privilege_groupbox.setLayout(privilege_layout)
        layout.addWidget(privilege_groupbox, 6, 0, 1, 2)

        # Страхование
        self.insurance_checkbox = QCheckBox("Страховка (+200 руб.)")
        layout.addWidget(self.insurance_checkbox, 7, 0, 1, 2)

        # Итоговая стоимость
        price_groupbox = QGroupBox("Итоговая стоимость")
        price_layout = QGridLayout()
        self.ticket_price_label = QLabel("Цена билета:")
        self.ticket_price_output = QLineEdit(readOnly=True)  
        price_layout.addWidget(self.ticket_price_label, 0, 0)
        price_layout.addWidget(self.ticket_price_output, 0, 1)
        price_groupbox.setLayout(price_layout)
        layout.addWidget(price_groupbox, 8, 0, 1, 2)

        # Ставка НДС
        self.vat_rate_label = QLabel("Ставка НДС (%):")
        self.vat_rate_input = QLineEdit()
        layout.addWidget(self.vat_rate_label, 9, 0)
        layout.addWidget(self.vat_rate_input, 9, 1)

        # Кнопка подтверждения заказа
        submit_button = QPushButton("Подтвердить заказ")
        submit_button.clicked.connect(self.submit_order)
        layout.addWidget(submit_button, 10, 0, 1, 2)

        # Добавляем виджет прокрутки
        vlayout = QVBoxLayout(self)
        vlayout.addWidget(scroll_area)
        self.update_place_numbers()

    def update_place_numbers(self):
        """Обновление списка доступных мест в зависимости от типа вагона."""
        carriage_type = self.carriage_type_combo.currentText()
        if carriage_type == "Плацкарт":
            main_places = list(range(1, 37))
            side_places = list(range(37, 55))
            
            lower_main_places = [f"{p}_нижнее" for p in main_places if p % 2 == 1]
            upper_main_places = [f"{p}_верхнее" for p in main_places if p % 2 == 0]
            side_lower_places = [f"{p}_нижнее" for p in side_places if p % 2 == 1]
            side_upper_places = [f"{p}_верхнее" for p in side_places if p % 2 == 0]

            all_places = lower_main_places + upper_main_places + side_lower_places + side_upper_places
        
        elif carriage_type == "Купе":
            lower_places = [f"{p}_нижнее" for p in range(1, 37) if p % 2 == 1]
            upper_places = [f"{p}_верхнее" for p in range(1, 37) if p % 2 == 0]
            all_places = lower_places + upper_places
        
        elif carriage_type == "СВ":
            sv_places = list(range(1, 19)) 
            all_places = [f"{p}_нижнее" for p in sv_places]
        
        self.place_number_input.clear()
        self.place_number_input.addItems(all_places)

    def submit_order(self):
        """Формирование и сохранение заказа."""
        passenger_data = {
            'surname': self.surname_input.text(),
            'name': self.name_input.text(),
            'patronymic': self.patronymic_input.text() if self.has_patronymic_checkbox.isChecked() else "",
            'gender': "Male" if self.male_radio.isChecked() else "Female",
            'birthday': self.birthday_edit.dateTime().toString("yyyy-MM-dd"),
            'document_series': self.document_series_input.text(),
            'document_number': self.document_number_input.text(),
            'citizenship': self.citizenship_combo.currentText(),
            'departure_station': self.departure_station_input.text(),
            'arrival_station': self.arrival_station_input.text(),
            'train': self.train_name_input.text(),
            'departure_date': self.departure_date_edit.date().toString("yyyy-MM-dd"),  
            'departure_time': self.departure_time_edit.time().toString("hh:mm"),      
            'arrival_date': self.arrival_date_edit.date().toString("yyyy-MM-dd"),      
            'arrival_time': self.arrival_time_edit.time().toString("hh:mm"),           
            'carriage_type': self.carriage_type_combo.currentText(),
            'place_number': self.place_number_input.currentText(),
            'privilege': self.get_privilege(),
            'insurance': self.insurance_checkbox.isChecked(),
            'linen': self.linen_checkbox.isChecked(),
            'animal': self.animal_checkbox.isChecked(),
            'baggage': self.baggage_checkbox.isChecked(),
            'vat_rate': float(self.vat_rate_input.text()) if self.vat_rate_input.text() != '' else 0,
            'carriage_number': self.carriage_number_input.text(),  
        }

        # Определение доступных мест
        ticket_controller = TicketController(DatabaseConnector())
        available_seats = ticket_controller.find_available_seats(passenger_data['train'])
        print(f"Доступные места: {available_seats}")

        # Проверка наличия выбранного места в доступных
        if passenger_data['place_number'] not in available_seats:
            raise ValueError("Selected seat is occupied or unavailable.")

        # Продолжаем оформление заказа
        distance = 1000  
        wagon_category = passenger_data['carriage_type']
        time_factor = TIME_FACTOR["weekdays"] 
        discount = self.calculate_discount(passenger_data)
        base_price = self.calculate_base_price(distance, wagon_category, time_factor, discount)

        vat_rate = passenger_data['vat_rate']
        insurance_cost = INSURANCE_COST if passenger_data['insurance'] else 0
        taxes_and_fees = self.calculate_tax_and_fee(base_price, vat_rate, insurance_cost)

        linen_fee = LINEN_FEE.get(wagon_category, 0) if passenger_data['linen'] else 0
        baggage_fee = self.calculate_baggage_fee(distance) if passenger_data['baggage'] else 0
        animal_transport_fee = ANIMAL_TRANSPORT_FEES.get("До 1000 км") if passenger_data['animal'] else 0  
        extra_hand_luggage_fee = EXTRA_HAND_LUGGAGE_FEE_PERCENT * base_price if passenger_data['baggage'] else 0
        total_cost = base_price + taxes_and_fees + linen_fee + baggage_fee + animal_transport_fee + extra_hand_luggage_fee

        passenger_data['total_cost'] = total_cost
        passenger_data_obj = PassengerData(**{
            'surname': passenger_data['surname'], 
            'name': passenger_data['name'], 
            'gender': passenger_data['gender'], 
            'birthday': passenger_data['birthday'], 
            'document_series': passenger_data['document_series'], 
            'document_number': passenger_data['document_number']
        })

        carriage_id = passenger_data['carriage_number']

        train_info_obj = TrainInfo(**{
            'train_id': passenger_data['train'], 
            'departure_station': passenger_data['departure_station'], 
            'arrival_station': passenger_data['arrival_station'], 
            'departure_time': passenger_data['departure_date'] + ' ' + passenger_data['departure_time'], 
            'arrival_time': passenger_data['arrival_date'] + ' ' + passenger_data['arrival_time'], 
            'carriage_type': passenger_data['carriage_type'], 
            'carriage_class': '',  
            'place_number': passenger_data['place_number'], 
            'privilege': passenger_data['privilege'], 
            'insurance': passenger_data['insurance'], 
            'base_fare': passenger_data['total_cost'], 
            'vat_rate': passenger_data['vat_rate'],
            'final_price': total_cost,
            'carriage_number': passenger_data['carriage_number'],
            'carriage_id': carriage_id  
        })

        ticket_controller.book_ticket(passenger_data_obj, train_info_obj, passenger_data['place_number'], total_cost)
        ticket_id = self.generate_unique_ticket_id()
        self.ticket_price_output.setText(str(total_cost))
        self.export_to_pdf(passenger_data, ticket_id)

    def calculate_base_price(self, distance, wagon_category, time_factor, discount):
        coefficient = COEF_WAGON.get(wagon_category, 1)
        return (distance * coefficient) * time_factor - discount

    def calculate_tax_and_fee(self, base_price, vat_rate, insurance):
        return base_price * (vat_rate / 100) + insurance

    def calculate_baggage_fee(self, distance: int):
        """
        Рассчитывает стоимость провоза багажа в зависимости от расстояния и веса.
        """
        for key, fees in BAGGAGE_COACH_FEES.items():
            dist_range, _ = key
            if dist_range.startswith('до'):
                max_dist = int(dist_range.split()[1])
                if distance <= max_dist:
                    return fees[0]
            elif '-' in dist_range:
                parts = dist_range.split('-')
                start = int(parts[0].strip())
                end = int(parts[1].split()[0].strip())
                if start <= distance <= end:
                    return fees[0]
        return None

    def get_privilege(self):
        if self.privilege_child_radio.isChecked():
            return "Child"
        elif self.privilege_student_radio.isChecked():
            return "Student"
        elif self.privilege_pensioner_radio.isChecked():
            return "Pensioner"
        elif self.privilege_disabled_radio.isChecked():
            return "Disabled"
        else:
            return "NoPrivilege"

    def calculate_discount(self, passenger_data):
        privilege = passenger_data['privilege']
        return DISCOUNTS.get(privilege, 0)

    def toggle_patronymic_field(self, state):
        if state:
            self.patronymic_input.show()
        else:
            self.patronymic_input.hide()

    def generate_unique_ticket_id(self):
        return str(uuid.uuid4()).replace('-', '')[:10].upper()

    def export_to_pdf(self, passenger_data, ticket_id):
        pdf_filename = f"ticket_{ticket_id}.pdf"
        doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
        styles = getSampleStyleSheet()
        elements = []

        title_style = styles["Heading1"]
        content_style = styles["Normal"]

        elements.append(Paragraph("Электронный билет", title_style))
        elements.append(Spacer(1, 12))

        info_lines = [
            f"<b>ФИО:</b> {passenger_data['surname']} {passenger_data['name']} {passenger_data['patronymic']}",
            f"<b>Пол:</b> {passenger_data['gender']}",
            f"<b>Дата рождения:</b> {passenger_data['birthday']}",
            f"<b>Гражданство:</b> {passenger_data['citizenship']}",
            f"<b>Станция отправления:</b> {passenger_data['departure_station']}",
            f"<b>Станция прибытия:</b> {passenger_data['arrival_station']}",
            f"<b>Поезд:</b> {passenger_data['train']}",
            f"<b>Дата отправления:</b> {passenger_data['departure_date']}, <b>Время отправления:</b> {passenger_data['departure_time']}",
            f"<b>Дата прибытия:</b> {passenger_data['arrival_date']}, <b>Время прибытия:</b> {passenger_data['arrival_time']}",
            f"<b>Тип вагона:</b> {passenger_data['carriage_type']}",
            f"<b>Номер вагона:</b> {passenger_data['carriage_number']}",
            f"<b>Номер места:</b> {passenger_data['place_number']}",
            f"<b>Привилегии:</b> {passenger_data['privilege']}",
            f"<b>Страховка:</b> {'Да' if passenger_data['insurance'] else 'Нет'}",
            f"<b>Постельное белье:</b> {'Да' if passenger_data['linen'] else 'Нет'}",
            f"<b>Животные:</b> {'Да' if passenger_data['animal'] else 'Нет'}",
            f"<b>Багаж:</b> {'Да' if passenger_data['baggage'] else 'Нет'}",
            f"<b>Общая стоимость:</b> {passenger_data['total_cost']} руб.",
            f"<b>Номер билета:</b> {ticket_id}"
        ]

        for line in info_lines:
            elements.append(Paragraph(line, content_style))
            elements.append(Spacer(1, 6))

        doc.build(elements)
        QMessageBox.information(self, "Заказ подтвержден", f"Сформирован электронный билет № {ticket_id}.\nPDF-файл доступен в рабочей директории.")

if __name__ == '__main__':
    app = QApplication([])
    window = OrderForm()
    window.show()
    app.exec()