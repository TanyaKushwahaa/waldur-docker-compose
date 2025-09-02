# Run this script on waldur shell to create users
# try:
#     import faker
# except ImportError:
#     import subprocess
#     import sys
#     subprocess.check_call([sys.executable, "-m", "pip", "install", "faker"])    
#     import faker

#---------------------------------------------------------------------------
# Run from here:
#---------------------------------------------------------------------------

import django
import os
# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "waldur_core.server.settings")

# Initialize Django
django.setup()

from faker import Faker
import random
from rest_framework.authtoken.models import Token
from waldur_core.core.models import User

fake = Faker(locale='en_GB')


universities = [
    ("Cardiff University", "cardiff.ac.uk"),
    ("University of Oxford", "oxford.ac.uk"),
    ("University of Cambridge", "cam.ac.uk"),
    ("Imperial College London", "imperial.ac.uk"),
    ("University College London", "ucl.ac.uk"),
    ("University of Edinburgh", "ed.ac.uk"),
    ("University of Manchester", "manchester.ac.uk"),
    ("King's College London", "kcl.ac.uk"),
    ("University of Bristol", "bristol.ac.uk"),
    ("University of Warwick", "warwick.ac.uk"),
    ("University of Glasgow", "glasgow.ac.uk"),
    ("University of Southampton", "soton.ac.uk"),
    ("University of Leeds", "leeds.ac.uk"),
    ("University of Birmingham", "bham.ac.uk"),
    ("University of Sheffield", "sheffield.ac.uk"),
    ("Queen Mary University of London", "qmul.ac.uk"),
    ("Lancaster University", "lancaster.ac.uk"),
    ("University of York", "york.ac.uk"),
    ("University of Nottingham", "nottingham.ac.uk"),
    ("University of Exeter", "exeter.ac.uk"),
    ("University of Durham", "durham.ac.uk"),
    ("University of Sussex", "sussex.ac.uk"),
    ("University of Bath", "bath.ac.uk"),
    ("University of Liverpool", "liverpool.ac.uk"),
    ("University of Leicester", "leicester.ac.uk"),
    ("University of Bangor", "bangor.ac.uk"),
    ("University of Kent", "kent.ac.uk"),
    ("University of Reading", "reading.ac.uk"),
    ("University of Newcastle", "newcastle.ac.uk"),
    ("University of Strathclyde", "strath.ac.uk"),
    ("University of Stirling", "stir.ac.uk"),
    ("University of Dundee", "dundee.ac.uk"),
    ("University of Aberdeen", "abdn.ac.uk"),
    ("University of Glasgow Caledonian", "gcu.ac.uk"),
    ("University of West Scotland", "uws.ac.uk"),
    ("Robert Gordon University", "rgu.ac.uk"),
    ("University of the Highlands and Islands", "uhi.ac.uk"),
    ("University of Stirling", "stir.ac.uk"),
    ("University of the West of England", "uwe.ac.uk"),
    ("University of Brighton", "brighton.ac.uk"),
    ("University of Portsmouth", "port.ac.uk"),
    ("University of Southampton Solent", "solent.ac.uk"),
    ("University of Chichester", "chi.ac.uk"),
    ("University of Winchester", "winchester.ac.uk"),
    ("University of Sussex", "sussex.ac.uk"),
    ("University of Surrey", "surrey.ac.uk"),
    ("University of East Anglia", "uea.ac.uk"),
    ("University of Essex", "essex.ac.uk")
]

# Function to create a single user
def create_waldur_user(name, job, phone_num, joining_date):

    user = User.objects.create(
        username=name.split()[0][:3].lower()+name.split()[1][:3].lower(),
        first_name=name.split()[0],
        last_name=name.split()[1],
        email=name.split()[0][:3].lower()+name.split()[1][:3].lower()+"@example.com",
        token_lifetime=None,
        native_name=name.split()[0],
        phone_number=phone_num,
        date_joined = joining_date, 
        is_staff = random.choices([True, False], weights=[2, 1], k=1)[0],  # 'True' is three times more likely to appear,
        preferred_language = "English", 
        organization = random.choice(universities)[0], 
        notifications_enabled = True,
        description =  "Faculty", 
        # is_superuser = random.choice([True, False]), 
        job_title = job,
        affiliations = random.choice(universities)[0],
        is_active=random.choices([True, False], weights=[3, 1], k=1)[0],  # 'True' is three times more likely to appear,
        password="password",
    )
    # Check if the username already exists
    if not User.objects.filter(username=user.username).exists():  # If username doesn't exist, save the user
        user.save()

    # token = Token.objects.get(user=user)
    return user

for i in range(1, 50):
    name = fake.name()
    job = fake.job()
    phone_num = "+44" + fake.numerify('7#########')
    joining_date = fake.date_time_this_year()

    create_waldur_user(name, job, phone_num, joining_date)


# # To delete users
# user = User.objects.exclude(email="admin@example.com")
# if user:
#     print(f"Deleting user: {user.username}")
#     user.delete()


#**************************************** TO TEST: by running  the .py file *******************************************************************************************





# try:
#     import faker
# except ImportError:
#     import subprocess
#     import sys
#     subprocess.check_call([sys.executable, "-m", "pip", "install", "faker"])    
#     import faker
                           
# from faker import Faker
# import random
# # from rest_framework.authtoken.models import Token
# # from waldur_core.core.models import User

# fake = Faker(locale='en_GB')


# universities = [
#     ("Cardiff University", "cardiff.ac.uk"),
#     ("University of Oxford", "oxford.ac.uk"),
#     ("University of Cambridge", "cam.ac.uk"),
#     ("Imperial College London", "imperial.ac.uk"),
#     ("University College London", "ucl.ac.uk"),
#     ("University of Edinburgh", "ed.ac.uk"),
#     ("University of Manchester", "manchester.ac.uk"),
#     ("King's College London", "kcl.ac.uk"),
#     ("University of Bristol", "bristol.ac.uk"),
#     ("University of Warwick", "warwick.ac.uk"),
#     ("University of Glasgow", "glasgow.ac.uk"),
#     ("University of Southampton", "soton.ac.uk"),
#     ("University of Leeds", "leeds.ac.uk"),
#     ("University of Birmingham", "bham.ac.uk"),
#     ("University of Sheffield", "sheffield.ac.uk"),
#     ("Queen Mary University of London", "qmul.ac.uk"),
#     ("Lancaster University", "lancaster.ac.uk"),
#     ("University of York", "york.ac.uk"),
#     ("University of Nottingham", "nottingham.ac.uk"),
#     ("University of Exeter", "exeter.ac.uk"),
#     ("University of Durham", "durham.ac.uk"),
#     ("University of Sussex", "sussex.ac.uk"),
#     ("University of Bath", "bath.ac.uk"),
#     ("University of Liverpool", "liverpool.ac.uk"),
#     ("University of Leicester", "leicester.ac.uk")
# ]

# # Function to create a single user
# def create_waldur_user(name, job, phone_num, joining_date):
#     # user = []
#     user = {"username":name.split()[0][:3].lower()+name.split()[1][:3].lower(),
#         "first_name":name.split()[0],
#         "last_name":name.split()[1],
#         "email":name.split()[0][:3].lower()+name.split()[1][:3].lower()+"@example.com",
#         "token_lifetime":None,
#         "native_name":name.split()[0],
#         "phone_number":phone_num,
#         "date_joined" : joining_date, 
#         "is_staff" : True, 
#         "preferred_language" : "English", 
#         "organization" : random.choice(universities)[0], 
#         "notifications_enabled" : True,
#         "description" :  "Faculty", 
#         "is_superuser" : random.choice([True, False]), 
#         "job_title" : job,
#         "affiliations" : random.choice(universities)[0],
#         "is_active" : random.choices([True, False], weights=[3, 1], k=1)[0],  # 'True' is three times more likely to appear,
#         "password" : "password"}
#     return user

#     # user = User.objects.create(
#     #     username=name.split()[0][:3].lower()+name.split()[1][:3].lower(),
#     #     first_name=name.split()[0],
#     #     last_name=name.split()[1],
#     #     email=name.split()[0][:3].lower()+name.split()[1][:3].lower()+"@example.com",
#     #     token_lifetime=None,
#     #     native_name=name.split()[0],
#     #     phone_number=phone_num,
#     #     date_joined = joining_date, 
#     #     is_staff = random.choice([True, False], weights=[2, 1], k=1)[0],  # 'True' is three times more likely to appear,
#     #     preferred_language = "English", 
#     #     organization = random.choice(universities)[0], 
#     #     notifications_enabled = True,
#     #     description =  "Faculty", 
#     #     is_superuser = random.choice([True, False]), 
#     #     job_title = job,
#     #     affiliations = random.choice(universities)[0],
#     #     is_active=random.choices([True, False], weights=[3, 1], k=1)[0],  # 'True' is three times more likely to appear,
#     #     password="password",
#     # )
#     # user.save()
    
#     # token = Token.objects.get(user=user)
#     # return user, token.key

# users = []
# for i in range(1, 5):
#     name = fake.name()
#     job = fake.job()
#     phone_num = "+44" + fake.numerify('7#########')
#     joining_date = fake.date_time_this_year()

#     users.append(create_waldur_user(name, job, phone_num, joining_date))


# for user in users:
#     print(user,"\n")

# # # To delete users
# # user = User.objects.filter(username__icontains="A").first()
# # if user:
# #     user.delete()