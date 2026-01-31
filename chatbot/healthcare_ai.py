from openai import OpenAI

client = OpenAI(api_key="")

import os


import pandas as pd
import re
from pathlib import Path

class HealthcareBot:
    def __init__(self):
        base_dir = Path(__file__).resolve().parent
        data_dir = base_dir / 'data'
        
        # Load datasets
        try:
            self.dataset = pd.read_csv(data_dir / 'dataset.csv')
            self.symptom_severity = pd.read_csv(data_dir / 'Symptom-severity.csv')
            self.symptom_description = pd.read_csv(data_dir / 'symptom_Description.csv')
            self.symptom_precaution = pd.read_csv(data_dir / 'symptom_precaution.csv')
            
            # Clean column names
            self.dataset.columns = self.dataset.columns.str.strip()
            self.symptom_severity.columns = self.symptom_severity.columns.str.strip()
            self.symptom_description.columns = self.symptom_description.columns.str.strip()
            self.symptom_precaution.columns = self.symptom_precaution.columns.str.strip()
            
            # Get all unique symptoms
            self.all_symptoms = set()
            for col in self.dataset.columns[1:]:
                symptoms = self.dataset[col].dropna().str.strip()
                self.all_symptoms.update(symptoms)
            self.all_symptoms = sorted([s for s in self.all_symptoms if s])
            
            # Get all diseases
            self.all_diseases = sorted(self.dataset['Disease'].unique())
            
        except Exception as e:
            print(f"Error loading data: {e}")
            self.dataset = None
    
    def normalize_text(self, text):
        """Normalize text for matching"""
        return re.sub(r'[^a-z0-9\s]', '', text.lower().strip())
    
    def find_matching_symptoms(self, user_input):
        """Find symptoms mentioned in user input"""
        normalized_input = self.normalize_text(user_input)
        found_symptoms = []
        
        for symptom in self.all_symptoms:
            normalized_symptom = self.normalize_text(symptom)
            if normalized_symptom in normalized_input or normalized_input in normalized_symptom:
                found_symptoms.append(symptom)
        
        return found_symptoms

    def generate_ai_response(self, dataset_response, user_message):
        """Enhance dataset response using AI"""
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system",
                     "content": "You are a safe healthcare assistant. Always remind users to consult a doctor."},
                    {"role": "user",
                     "content": f"User symptoms: {user_message}\nDataset result: {dataset_response}\nExplain in simple language."}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return dataset_response + "\n\n(AI enhancement unavailable)"

    def predict_disease(self, symptoms):
        """Predict possible diseases based on symptoms"""
        if not symptoms:
            return []
        
        possible_diseases = {}
        
        for _, row in self.dataset.iterrows():
            disease = row['Disease']
            disease_symptoms = []
            
            for col in self.dataset.columns[1:]:
                if pd.notna(row[col]):
                    disease_symptoms.append(row[col].strip())
            
            match_count = sum(1 for s in symptoms if s in disease_symptoms)
            
            if match_count > 0:
                confidence = (match_count / len(disease_symptoms)) * 100
                possible_diseases[disease] = {
                    'confidence': confidence,
                    'matched_symptoms': match_count,
                    'total_symptoms': len(disease_symptoms)
                }
        
        # Sort by confidence
        sorted_diseases = sorted(possible_diseases.items(), 
                                key=lambda x: x[1]['confidence'], 
                                reverse=True)
        
        return sorted_diseases[:3]  # Return top 3
    
    def get_disease_info(self, disease):
        """Get description and precautions for a disease"""
        info = {'description': '', 'precautions': []}
        
        # Get description
        desc_row = self.symptom_description[
            self.symptom_description['Disease'].str.strip() == disease
        ]
        if not desc_row.empty:
            info['description'] = desc_row.iloc[0]['Description']
        
        # Get precautions
        prec_row = self.symptom_precaution[
            self.symptom_precaution['Disease'].str.strip() == disease
        ]
        if not prec_row.empty:
            for col in ['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']:
                if col in prec_row.columns and pd.notna(prec_row.iloc[0][col]):
                    info['precautions'].append(prec_row.iloc[0][col])
        
        return info

    def generate_response(self, user_message):
        """Generate response based on user message"""
        if self.dataset is None:
            return "Sorry, I'm having trouble accessing the medical database. Please try again later."

        original_message = user_message
        user_message = user_message.lower().strip()

        # Greetings
        greetings = ['hello', 'hi', 'hey', 'namaste', 'good morning', 'good afternoon', 'good evening']
        if any(greet in user_message for greet in greetings):
            response = ("Hello! I'm your AI Healthcare Assistant. 👋\n\n"
                        "I can help you understand possible health conditions based on your symptoms. "
                        "Please describe your symptoms, and I'll do my best to assist you.\n\n"
                        "⚠️ Disclaimer: This is for informational purposes only. Please consult a healthcare professional for proper diagnosis.")

            return self.generate_ai_response(response, original_message)

        # Help
        if 'help' in user_message:
            response = ("I can help you by:\n"
                        "1. Analyzing your symptoms\n"
                        "2. Suggesting possible conditions\n"
                        "3. Providing precautionary measures\n\n"
                        "Just tell me about your symptoms, for example:\n"
                        "- 'I have fever and headache'\n"
                        "- 'I'm experiencing itching and skin rash'")

            return self.generate_ai_response(response, original_message)

        # Find symptoms in user message
        symptoms = self.find_matching_symptoms(user_message)

        if not symptoms:
            response = ("I couldn't identify any specific symptoms in your message. "
                        "Please describe your symptoms clearly. For example:\n"
                        "- 'I have fever, cough, and headache'\n"
                        "- 'I'm experiencing stomach pain and vomiting'\n\n"
                        f"Some common symptoms I can recognize: {', '.join(self.all_symptoms[:10])}...")

            return self.generate_ai_response(response, original_message)

        # Predict diseases
        diseases = self.predict_disease(symptoms)

        if not diseases:
            response = (f"Based on the symptoms you mentioned ({', '.join(symptoms)}), "
                        "I couldn't find a matching condition in my database. "
                        "Please consult a healthcare professional for proper evaluation.")

            return self.generate_ai_response(response, original_message)

        # Build dataset response
        response = f"📋 Symptoms Identified: {', '.join(symptoms)}\n\n"
        response += "🔍 Possible Conditions:\n\n"

        for i, (disease, data) in enumerate(diseases, 1):
            info = self.get_disease_info(disease)

            response += f"{i}. {disease} (Confidence: {data['confidence']:.1f}%)\n"

            if info['description']:
                response += f"   {info['description']}\n"

            if info['precautions']:
                response += "   Precautions:\n"
                for prec in info['precautions']:
                    response += f"      • {prec}\n"

            response += "\n"

        response += ("\n⚠️ Important: This is an AI-based prediction for informational purposes only. "
                     "Please consult a qualified healthcare professional.")

        # 🔥 STEP 6: AI enhancement
        ai_response = self.generate_ai_response(response, original_message)
        return ai_response
healthcare_bot = HealthcareBot()


