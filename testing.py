from locust import HttpUser, task, between
import random

class OrderUser(HttpUser):
    wait_time = between(1, 3)  # simulácia prestávky medzi objednávkami

    @task
    def create_order(self):
        self.client.post("/orders", json={
            "user": f"user{random.randint(1,100)}",
            "items": [{"name": "Book", "quantity": random.randint(1,3), "price": random.randint(5, 100)}]
            
        })
