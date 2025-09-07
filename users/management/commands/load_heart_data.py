from django.core.management.base import BaseCommand
from users.models import HeartDataModel
import random

class Command(BaseCommand):
    help = 'Load sample heart data for testing'

    def handle(self, *args, **options):
        # Sample heart data (based on UCI Heart Disease dataset)
        sample_data = [
            # age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal, target
            [63, 1, 3, 145, 233, 1, 0, 150, 0, 2.3, 0, 0, 1, 1],
            [37, 1, 2, 130, 250, 0, 1, 187, 0, 3.5, 0, 0, 2, 1],
            [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2, 1],
            [56, 1, 1, 120, 236, 0, 1, 178, 0, 0.8, 2, 0, 2, 1],
            [57, 0, 0, 120, 354, 0, 1, 163, 1, 0.6, 2, 0, 2, 1],
            [57, 1, 0, 140, 192, 0, 1, 148, 0, 0.4, 1, 0, 1, 1],
            [56, 0, 1, 140, 294, 0, 0, 153, 0, 1.3, 1, 0, 2, 1],
            [44, 1, 1, 120, 263, 0, 1, 173, 0, 0.0, 2, 0, 3, 1],
            [52, 1, 2, 172, 199, 1, 1, 162, 0, 0.5, 2, 0, 3, 1],
            [57, 1, 2, 150, 168, 0, 1, 174, 0, 1.6, 2, 0, 2, 1],
            [54, 1, 0, 140, 239, 0, 1, 160, 0, 1.2, 2, 0, 2, 1],
            [48, 0, 2, 130, 275, 0, 1, 139, 0, 0.2, 2, 0, 2, 1],
            [49, 1, 1, 130, 266, 0, 1, 171, 0, 0.6, 2, 0, 2, 1],
            [64, 1, 1, 110, 211, 0, 0, 144, 1, 1.8, 1, 0, 2, 1],
            [58, 0, 1, 150, 283, 1, 0, 162, 0, 1.0, 2, 0, 2, 1],
            [58, 1, 2, 120, 284, 0, 1, 160, 0, 1.8, 2, 0, 2, 1],
            [58, 1, 2, 140, 211, 1, 0, 165, 1, 0.0, 2, 0, 2, 1],
            [60, 0, 0, 150, 258, 0, 0, 157, 0, 2.6, 1, 2, 3, 1],
            [50, 0, 0, 120, 219, 0, 1, 158, 0, 1.6, 1, 0, 2, 1],
            [58, 0, 0, 120, 340, 0, 1, 172, 0, 0.0, 2, 0, 2, 1],
            # Add more sample data for better ML training
            [66, 0, 0, 150, 226, 0, 1, 114, 0, 2.6, 0, 0, 1, 0],
            [67, 0, 0, 120, 237, 0, 1, 71, 0, 1.0, 0, 0, 1, 0],
            [37, 1, 0, 130, 250, 0, 1, 187, 0, 3.5, 0, 0, 2, 0],
            [41, 0, 1, 130, 204, 0, 0, 172, 0, 1.4, 2, 0, 2, 0],
            [56, 1, 1, 120, 236, 0, 1, 178, 0, 0.8, 2, 0, 2, 0],
            [57, 0, 0, 120, 354, 0, 1, 163, 1, 0.6, 2, 0, 2, 0],
            [57, 1, 0, 140, 192, 0, 1, 148, 0, 0.4, 1, 0, 1, 0],
            [56, 0, 1, 140, 294, 0, 0, 153, 0, 1.3, 1, 0, 2, 0],
            [44, 1, 1, 120, 263, 0, 1, 173, 0, 0.0, 2, 0, 3, 0],
            [52, 1, 2, 172, 199, 1, 1, 162, 0, 0.5, 2, 0, 3, 0],
        ]

        # Clear existing data
        HeartDataModel.objects.all().delete()
        
        # Create new records
        for data in sample_data:
            HeartDataModel.objects.create(
                age=data[0],
                sex=data[1],
                cp=data[2],
                trestbps=data[3],
                chol=data[4],
                fbs=data[5],
                restecg=data[6],
                thalach=data[7],
                exang=data[8],
                oldpeak=data[9],
                slope=data[10],
                ca=data[11],
                thal=data[12],
                target=data[13]
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully loaded {len(sample_data)} heart data records')
        )


