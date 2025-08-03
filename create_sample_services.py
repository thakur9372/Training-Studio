#!/usr/bin/env python
"""
Script to create sample services for the gym management system
Run this script after setting up the database
"""

import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'GymManagement.settings')
django.setup()

from GymManagement.gymapp.models import Service

def create_sample_services():
    """Create sample services for the gym"""
    
    services_data = [
        # Fitness Training Services
        {
            'name': 'Personal Training',
            'description': 'One-on-one personalized training sessions with certified fitness trainers. Get customized workout plans tailored to your goals, whether it\'s weight loss, muscle building, or overall fitness improvement.',
            'category': 'fitness',
            'price': 1500.00,
            'duration': '60 minutes per session',
            'is_featured': True,
        },
        {
            'name': 'Group Fitness Classes',
            'description': 'High-energy group classes including Zumba, HIIT, Yoga, Pilates, and more. Perfect for those who enjoy working out in a motivating group environment.',
            'category': 'fitness',
            'price': 500.00,
            'duration': '45-60 minutes per class',
            'is_featured': True,
        },
        {
            'name': 'Strength Training',
            'description': 'Comprehensive strength training programs using free weights, machines, and bodyweight exercises. Build muscle, increase strength, and improve overall fitness.',
            'category': 'fitness',
            'price': 800.00,
            'duration': '45 minutes per session',
            'is_featured': False,
        },
        {
            'name': 'Cardio Training',
            'description': 'Cardiovascular fitness programs including running, cycling, rowing, and elliptical training. Improve heart health and endurance.',
            'category': 'fitness',
            'price': 600.00,
            'duration': '30-45 minutes per session',
            'is_featured': False,
        },
        
        # Wellness & Recovery Services
        {
            'name': 'Massage Therapy',
            'description': 'Professional massage therapy to relieve muscle tension, reduce stress, and promote recovery. Various techniques available including Swedish, deep tissue, and sports massage.',
            'category': 'wellness',
            'price': 2000.00,
            'duration': '60 minutes per session',
            'is_featured': True,
        },
        {
            'name': 'Yoga Classes',
            'description': 'Mind-body wellness through yoga practice. Improve flexibility, balance, and mental clarity with our experienced yoga instructors.',
            'category': 'wellness',
            'price': 400.00,
            'duration': '60 minutes per class',
            'is_featured': False,
        },
        {
            'name': 'Recovery Sessions',
            'description': 'Specialized recovery sessions using foam rolling, stretching, and mobility work. Essential for injury prevention and muscle recovery.',
            'category': 'wellness',
            'price': 300.00,
            'duration': '30 minutes per session',
            'is_featured': False,
        },
        
        # Nutrition Services
        {
            'name': 'Nutrition Consultation',
            'description': 'Personalized nutrition plans and dietary advice from certified nutritionists. Get expert guidance on meal planning, supplements, and healthy eating habits.',
            'category': 'nutrition',
            'price': 1200.00,
            'duration': '60 minutes per consultation',
            'is_featured': True,
        },
        {
            'name': 'Meal Planning',
            'description': 'Customized meal plans designed to support your fitness goals. Includes recipes, shopping lists, and nutritional guidance.',
            'category': 'nutrition',
            'price': 800.00,
            'duration': 'Monthly plans',
            'is_featured': False,
        },
        {
            'name': 'Supplement Guidance',
            'description': 'Expert advice on supplements, vitamins, and nutritional products. Learn what supplements are right for your goals and how to use them safely.',
            'category': 'nutrition',
            'price': 500.00,
            'duration': '30 minutes per session',
            'is_featured': False,
        },
        
        # Specialized Programs
        {
            'name': 'Weight Loss Program',
            'description': 'Comprehensive weight loss program combining exercise, nutrition, and lifestyle coaching. Achieve sustainable weight loss with professional support.',
            'category': 'specialized',
            'price': 3000.00,
            'duration': '12-week program',
            'is_featured': True,
        },
        {
            'name': 'Muscle Building Program',
            'description': 'Specialized program for muscle building and strength development. Includes progressive training plans and nutrition guidance.',
            'category': 'specialized',
            'price': 2500.00,
            'duration': '8-week program',
            'is_featured': False,
        },
        {
            'name': 'Senior Fitness Program',
            'description': 'Age-appropriate fitness programs designed for seniors. Focus on mobility, balance, strength, and overall health maintenance.',
            'category': 'specialized',
            'price': 600.00,
            'duration': '45 minutes per session',
            'is_featured': False,
        },
    ]
    
    created_count = 0
    for service_data in services_data:
        service, created = Service.objects.get_or_create(
            name=service_data['name'],
            defaults=service_data
        )
        if created:
            created_count += 1
            print(f"Created service: {service.name}")
        else:
            print(f"Service already exists: {service.name}")
    
    print(f"\nTotal services created: {created_count}")
    print("Sample services have been added to the database!")

if __name__ == '__main__':
    create_sample_services() 