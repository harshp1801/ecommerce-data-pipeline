from faker import Faker
import faker_commerce
fake = Faker()
fake_prod = Faker()
fake_prod.add_provider(faker_commerce.Provider)
import random
from datetime import timedelta
class synthetic_tables:
    def generate_users(i):
        return {  
            "user_id":f"uid-{i}",
            "user_name":fake.name(),
            "user_email":fake.email(),
            "city":fake.city(),
            "phone":fake.phone_number(),
            "Zip_code":fake.zipcode(),
            "signup_date":fake.date_this_year().isoformat()    
            }
    
    def products_catalog(i):
        return {                    
            "product_id":f"prod_id-{i}",
            "category":fake_prod.ecommerce_category(),
            "product_name":fake_prod.ecommerce_name(),
            "price":fake_prod.pydecimal(left_digits=random.randint(1,4), right_digits=2, positive=True)
                }

    def events(i, user_id,product_id):
        session_events = []
        base_time = fake.date_time_between(start_date='-7d', end_date='now')
        session_events.append({
            "event_id": f"event_id-{i}",
            "user_id": user_id,
            "product_id": product_id,
            "event_type": "product_view",
            "price": float(round(random.uniform(100, 5000), 2)),
            "event_created_at": base_time.isoformat(),
            "event_date": base_time.date().isoformat()
        })

        if random.random() < 0.5:
            cart_time = base_time + timedelta(minutes=random.randint(1, 30))

            session_events.append({
                "event_id": f"event_id-{i}",
                "user_id": user_id,
                "product_id": product_id,
                "event_type": "add_to_cart",
                "price": float(round(random.uniform(100, 5000), 2)),
                "event_created_at": cart_time.isoformat(),
                "event_date": cart_time.date().isoformat()
            })

            if random.random() < 0.3:
                purchase_time = cart_time + timedelta(minutes=random.randint(1, 20))

                session_events.append({
                    "event_id": f"event_id-{i}",
                    "user_id": user_id,
                    "product_id": product_id,
                    "event_type": "purchase",
                    "price": float(round(random.uniform(100, 5000), 2)),
                    "event_created_at": purchase_time.isoformat(),
                    "event_date": purchase_time.date().isoformat()
                })
        return session_events