# -*- coding: utf-8 -*-
import requests
import json
import time
import sys

# --- تنظیمات اولیه ---
TOKEN = '8952589890:AAHju-M1gmBTbAmPdvoxXGF0f_0PVYKwGk8'  # توکن رباتت رو اینجا بذار
BASE_URL = f'https://api.telegram.org/bot{TOKEN}'

# --- اطلاعات دسته‌بندی شده ---
INFO = {
    'chart': {
        'title': '📚 چارت درسی کامل (ورودی ۱۴۰۴ به بعد)',
        'data': {
            'ترم اول': {
                'توضیحات': '⚠️ کد دروس تخصصی با ۷۰۰۰۰۳۸ شروع میشه\nحداکثر ۲ واحد عمومی اسلامی در هر ترم',
                'دروس': [
                    {'کد': '7000038451', 'نام': 'ریاضیات زیستی', 'نظری': 3, 'عملی': 0, 'نوع': 'پایه'},
                    {'کد': '7000038452', 'نام': 'شیمی عمومی', 'نظری': 3, 'عملی': 0, 'نوع': 'پایه'},
                    {'کد': '7000038455', 'نام': 'آز - شیمی عمومی', 'نظری': 0, 'عملی': 1, 'نوع': 'پایه', 'هم‌نیاز': 'شیمی عمومی'},
                    {'کد': '7000038456', 'نام': 'فیزیک عمومی', 'نظری': 3, 'عملی': 0, 'نوع': 'پایه'},
                    {'کد': '7000038457', 'نام': 'آز - فیزیک عمومی', 'نظری': 0, 'عملی': 1, 'نوع': 'پایه', 'هم‌نیاز': 'فیزیک عمومی'},
                    {'کد': '7000038535', 'نام': 'مبانی جانور شناسی', 'نظری': 2, 'عملی': 0, 'نوع': 'تخصصی'},
                    {'کد': '7000038537', 'نام': 'آز - مبانی جانور شناسی', 'نظری': 0, 'عملی': 1, 'نوع': 'تخصصی', 'هم‌نیاز': 'مبانی جانور شناسی'},
                    {'کد': '7000038642', 'نام': 'ایمنی زیستی', 'نظری': 1, 'عملی': 0, 'نوع': 'اختیاری'},
                    {'کد': '99093', 'نام': 'زبان انگلیسی پیش دانشگاهی - ترکیبی', 'نظری': 2, 'عملی': 0, 'نوع': 'عمومی'}
                ],
                'جمع واحدها': 18
            },
            'ترم دوم': {
                'دروس': [
                    {'کد': '7000038485', 'نام': 'آمار زیستی', 'نظری': 2, 'عملی': 0, 'نوع': 'پایه', 'پیش‌نیاز': 'ریاضیات زیستی'},
                    {'کد': '7000038489', 'نام': 'کارگاه آمار زیستی', 'نظری': 0, 'عملی': 1, 'نوع': 'پایه', 'هم‌نیاز': 'آمار زیستی'},
                    {'کد': '7000038499', 'نام': 'مبانی برنامه نویسی', 'نظری': 2, 'عملی': 1, 'نوع': 'پایه', 'پیش‌نیاز': 'ریاضیات زیستی'},
                    {'کد': '7000038458', 'نام': 'شیمی آلی', 'نظری': 3, 'عملی': 0, 'نوع': 'پایه', 'پیش‌نیاز': 'شیمی عمومی'},
                    {'کد': '7000038460', 'نام': 'آز - شیمی آلی', 'نظری': 0, 'عملی': 1, 'نوع': 'پایه', 'هم‌نیاز': 'شیمی آلی'},
                    {'کد': '7000038538', 'نام': 'مبانی گیاه شناسی', 'نظری': 2, 'عملی': 0, 'نوع': 'تخصصی'},
                    {'کد': '7000038541', 'نام': 'آز - مبانی گیاه شناسی', 'نظری': 0, 'عملی': 1, 'نوع': 'تخصصی', 'هم‌نیاز': 'مبانی گیاه شناسی'},
                    {'کد': '90128', 'نام': 'دانش خانواده و جمعیت', 'نظری': 2, 'عملی': 0, 'نوع': 'عمومی', 'پیش‌نیاز': 'اجباری ترم 1 یا 2'},
                    {'کد': '90029', 'نام': 'فارسی عمومی', 'نظری': 3, 'عملی': 0, 'نوع': 'عمومی'}
                ],
                'جمع واحدها': 18
            },
            'ترم سوم': {
                'دروس': [
                    {'کد': '7000038534', 'نام': 'مبانی زیست شناسی تکوینی', 'نظری': 3, 'عملی': 0, 'نوع': 'تخصصی', 'پیش‌نیاز': 'مبانی گیاه شناسی و جانورشناسی'},
                    {'کد': '7000038525', 'نام': 'بیوشیمی ساختار', 'نظری': 3, 'عملی': 0, 'نوع': 'تخصصی', 'پیش‌نیاز': 'شیمی آلی'},
                    {'کد': '7000038526', 'نام': 'آز - بیوشیمی ساختار', 'نظری': 0, 'عملی': 1, 'نوع': 'تخصصی', 'هم‌نیاز': 'بیوشیمی ساختار'},
                    {'کد': '7000038631', 'نام': 'زیست شناسی پرتوی', 'نظری': 2, 'عملی': 0, 'نوع': 'اختیاری', 'پیش‌نیاز': 'فیزیک عمومی'},
                    {'کد': '7000038529', 'نام': 'ژنتیک پایه', 'نظری': 3, 'عملی': 0, 'نوع': 'تخصصی', 'پیش‌نیاز': 'آمار زیستی'},
                    {'کد': '7000038530', 'نام': 'آز - ژنتیک', 'نظری': 0, 'عملی': 1, 'نوع': 'تخصصی', 'هم‌نیاز': 'ژنتیک پایه'},
                    {'کد': '7000038533', 'نام': 'مبانی بوم شناسی', 'نظری': 2, 'عملی': 0, 'نوع': 'تخصصی', 'پیش‌نیاز': 'از نیمسال سوم به بعد'},
                    {'کد': '99090', 'نام': 'زبان انگلیسی - ترکیبی1', 'نظری': 1, 'عملی': 0, 'نوع': 'عمومی'},
                    {'کد': '99079', 'نام': 'تربیت بدنی1', 'نظری': 0.5, 'عملی': 0.5, 'نوع': 'عمومی'}
                ],
                'جمع واحدها': 19
            }
        }
    },
    'calendar': {
        'title': '📅 تقویم ترم سوم ۱۴۰۶-۱۴۰۵',
        'data': {
            '🔶 ثبت‌نام': '۲۴ مرداد الی ۱۲ شهریور ۱۴۰۵',
            '🔶 شروع کلاس‌ها': '۲۱ شهریور ۱۴۰۵',
            '🔶 حذف و اضافه': '۲۸ شهریور الی ۲ مهر ۱۴۰۵',
            '🔶 میان ترم': '۹ الی ۱۴ آبان ۱۴۰۵',
            '🔶 پایان کلاس‌ها': '۱۰ دی ۱۴۰۵',
            '🔶 امتحانات': '۱۲ الی ۲۴ دی ۱۴۰۵'
        }
    },
    'contacts': {
        'title': '📞 تلفن‌های مهم',
        'data': {
            'دفتر دانشکده': '۰۲۶-۳۲۲۰۴۰۰۰',
            'آموزش': '۰۲۶-۳۲۲۰۴۰۲۰',
            'پژوهش': '۰۲۶-۳۲۲۰۴۰۳۰',
            'دانشجویی': '۰۲۶-۳۲۲۰۴۰۴۰'
        }
    },
    'professors': {
        'title': '👨‍🏫 اساتید گروه',
        'data': {
            'دکتر رضایی': 'زیست سلولی - شنبه ۱۰-۱۲',
            'دکتر کریمی': 'زیست مولکولی - یکشنبه ۱۴-۱۶',
            'دکتر محمدی': 'بیوشیمی - دوشنبه ۸-۱۰'
        }
    }
}

# --- توابع کمکی ---
def send_message(chat_id, text, keyboard=None):
    """ارسال پیام با یا بدون کیبورد"""
    url = f'{BASE_URL}/sendMessage'
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'Markdown'
    }
    
    if keyboard:
        payload['reply_markup'] = json.dumps(keyboard)
    
    try:
        response = requests.post(url, data=payload)
        return response.json()
    except Exception as e:
        print(f"خطا در ارسال پیام: {e}")
        return None

def edit_message(chat_id, message_id, text, keyboard=None):
    """ویرایش پیام"""
    url = f'{BASE_URL}/editMessageText'
    payload = {
        'chat_id': chat_id,
        'message_id': message_id,
        'text': text,
        'parse_mode': 'Markdown'
    }
    
    if keyboard:
        payload['reply_markup'] = json.dumps(keyboard)
    
    try:
        response = requests.post(url, data=payload)
        return response.json()
    except Exception as e:
        print(f"خطا در ویرایش: {e}")
        return None

def get_updates(offset=None):
    """دریافت آپدیت‌ها"""
    url = f'{BASE_URL}/getUpdates'
    params = {'timeout': 30, 'offset': offset}
    try:
        response = requests.get(url, params=params)
        return response.json().get('result', [])
    except Exception as e:
        print(f"خطا در دریافت: {e}")
        return []

# --- کیبوردها ---
def main_menu_keyboard():
    """کیبورد منوی اصلی"""
    return {
        'inline_keyboard': [
            [{'text': '📚 چارت درسی', 'callback_data': 'chart'}],
            [{'text': '📅 تقویم ترم سوم', 'callback_data': 'calendar'}],
            [{'text': '📞 تلفن‌ها', 'callback_data': 'contacts'}],
            [{'text': '👨‍🏫 اساتید', 'callback_data': 'professors'}],
            [{'text': '❓ راهنما', 'callback_data': 'help'}]
        ]
    }

def semester_menu_keyboard():
    """کیبورد انتخاب ترم"""
    return {
        'inline_keyboard': [
            [{'text': 'ترم ۱', 'callback_data': 'semester_1'}, {'text': 'ترم ۲', 'callback_data': 'semester_2'}],
            [{'text': 'ترم ۳', 'callback_data': 'semester_3'}],
            [{'text': '🔙 بازگشت', 'callback_data': 'back'}]
        ]
    }

def back_keyboard():
    """کیبورد بازگشت"""
    return {
        'inline_keyboard': [
            [{'text': '🔙 بازگشت به منو', 'callback_data': 'back'}]
        ]
    }

# --- نمایش اطلاعات ---
def format_semester(semester_name, semester_data):
    """فرمت کردن اطلاعات ترم"""
    text = f"📚 *{semester_name}*\n\n"
    
    if 'توضیحات' in semester_data:
        text += f"{semester_data['توضیحات']}\n\n"
    
    if 'دروس' in semester_data:
        for idx, lesson in enumerate(semester_data['دروس'], 1):
            text += f"{idx}. {lesson['نام']}\n"
            text += f"   📌 کد: {lesson['کد']} | نظری: {lesson['نظری']} | عملی: {lesson['عملی']}\n"
            
            if 'پیش‌نیاز' in lesson and lesson['پیش‌نیاز'] != '-':
                text += f"   ⚠️ پیش‌نیاز: {lesson['پیش‌نیاز']}\n"
            if 'هم‌نیاز' in lesson and lesson['هم‌نیاز'] != '-':
                text += f"   🔄 هم‌نیاز: {lesson['هم‌نیاز']}\n"
            text += "\n"
    
    if 'جمع واحدها' in semester_data:
        text += f"📊 جمع واحدها: {semester_data['جمع واحدها']} واحد"
    
    return text

def format_info(section):
    """فرمت کردن اطلاعات بخش‌های مختلف"""
    text = f"📌 *{section['title']}*\n\n"
    
    if isinstance(section['data'], dict):
        for key, value in section['data'].items():
            text += f"▫️ {key}:\n   {value}\n\n"
    else:
        for item in section['data']:
            text += f"{item}\n"
    
    return text

# --- پردازش کامندها ---
def process_command(chat_id, message_id, command):
    """پردازش کامندهای دریافتی"""
    
    if command == '/start':
        welcome = (
            "🧬 *به ربات ورودی‌های ۴۰۴ ژنتیک خوش اومدید!*\n\n"
            "🔬 این ربات برای دسترسی سریع به اطلاعات رشته زیست شناسی سلولی و مولکولی دانشگاه آزاد کرج طراحی شده.\n\n"
            "📌 لطفا برای ادامه یکی از گزینه‌های زیر رو انتخاب کنید:"
        )
        send_message(chat_id, welcome, main_menu_keyboard())
        return
    
    if command == 'chart':
        text = "📚 لطفاً ترم مورد نظر را انتخاب کنید:"
        send_message(chat_id, text, semester_menu_keyboard())
        return
    
    if command.startswith('semester_'):
        semester_num = command.split('_')[1]
        semester_names = ['اول', 'دوم', 'سوم']
        semester_key = f"ترم {semester_names[int(semester_num)-1]}"
        
        if semester_key in INFO['chart']['data']:
            semester_data = INFO['chart']['data'][semester_key]
            text = format_semester(semester_key, semester_data)
            send_message(chat_id, text, back_keyboard())
        return
    
    if command in INFO:
        section = INFO[command]
        text = format_info(section)
        send_message(chat_id, text, back_keyboard())
        return
    
    if command == 'back':
        welcome = "🧬 *منوی اصلی:*"
        send_message(chat_id, welcome, main_menu_keyboard())
        return

# --- تابع اصلی ---
def main():
    print("🤖 ربات ورودی‌های ۴۰۴ ژنتیک در حال اجراست...")
    print("برای متوقف کردن Ctrl+C رو بزنید")
    
    last_update_id = 0
    
    while True:
        try:
            updates = get_updates(last_update_id + 1)
            
            for update in updates:
                last_update_id = update['update_id']
                
                # پیام‌های متنی
                if 'message' in update:
                    message = update['message']
                    chat_id = message['chat']['id']
                    
                    if 'text' in message:
                        text = message['text']
                        process_command(chat_id, None, text)
                
                # کلیک روی دکمه‌ها
                elif 'callback_query' in update:
                    callback = update['callback_query']
                    chat_id = callback['message']['chat']['id']
                    message_id = callback['message']['message_id']
                    data = callback['data']
                    
                    # حذف دکمه‌های قدیمی
                    edit_message(chat_id, message_id, "⏳ در حال پردازش...")
                    
                    # پردازش درخواست
                    process_command(chat_id, message_id, data)
            
            time.sleep(1)
            
        except KeyboardInterrupt:
            print("\n🛑 ربات متوقف شد")
            break
        except Exception as e:
            print(f"⚠️ خطا: {e}")
            time.sleep(5)

# --- اجرا ---
if __name__ == '__main__':
    main()
