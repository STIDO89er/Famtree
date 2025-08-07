import json
from datetime import datetime
import os

class Person:
    def __init__(self, first_name, last_name, birthdate, father=None, mother=None, 
                 spouse=None, children=None, last_location=None, 
                 contact_number=None, death_date=None):
        self.first_name = first_name
        self.last_name = last_name
        self.birthdate = birthdate
        self.father = father
        self.mother = mother
        self.spouse = spouse
        self.children = children if children else []
        self.last_location = last_location
        self.contact_number = contact_number
        self.death_date = death_date
    
    def to_dict(self):
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "birthdate": self.birthdate,
            "father": self.father,
            "mother": self.mother,
            "spouse": self.spouse,
            "children": self.children,
            "last_location": self.last_location,
            "contact_number": self.contact_number,
            "death_date": self.death_date,
            "is_alive": self.death_date is None
        }

class FamilyTree:
    def __init__(self):
        self.people = {}
        self.filename = "family_tree.json"
        
    def add_person(self, person):
        if person.first_name + " " + person.last_name in self.people:
            print(f"{person.first_name} {person.last_name} already exists in the family tree.")
            return False
        self.people[person.first_name + " " + person.last_name] = person
        self.update_relatives(person)
        return True
    
    def update_relatives(self, person):
        # Update father's children list
        if person.father and person.father in self.people:
            self.people[person.father].children.append(person.first_name + " " + person.last_name)
        
        # Update mother's children list
        if person.mother and person.mother in self.people:
            self.people[person.mother].children.append(person.first_name + " " + person.last_name)
        
        # Update spouse's spouse reference
        if person.spouse and person.spouse in self.people:
            self.people[person.spouse].spouse = person.first_name + " " + person.last_name
    
    def save_to_file(self):
        data = {name: person.to_dict() for name, person in self.people.items()}
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"Family tree saved to {self.filename}")
    
    def load_from_file(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for name, person_data in data.items():
                    self.people[name] = Person(
                        first_name=person_data['first_name'],
                        last_name=person_data['last_name'],
                        birthdate=person_data['birthdate'],
                        father=person_data['father'],
                        mother=person_data['mother'],
                        spouse=person_data['spouse'],
                        children=person_data['children'],
                        last_location=person_data['last_location'],
                        contact_number=person_data['contact_number'],
                        death_date=person_data['death_date']
                    )
            print(f"Family tree loaded from {self.filename}")
            return True
        return False
    
    def find_person(self, first_name, last_name):
        full_name = f"{first_name} {last_name}"
        return self.people.get(full_name)
    
    def get_siblings(self, first_name, last_name):
        person = self.find_person(first_name, last_name)
        if not person or (not person.father and not person.mother):
            return []
        
        siblings = set()
        if person.father and person.father in self.people:
            siblings.update(self.people[person.father].children)
        if person.mother and person.mother in self.people:
            siblings.update(self.people[person.mother].children)
        
        siblings.discard(f"{first_name} {last_name}")
        return list(siblings)
    
    def get_cousins(self, first_name, last_name):
        person = self.find_person(first_name, last_name)
        if not person:
            return []
        
        cousins = []
        # Get parents' siblings (aunts/uncles)
        parents_siblings = []
        if person.father:
            parents_siblings.extend(self.get_siblings(*person.father.split()))
        if person.mother:
            parents_siblings.extend(self.get_siblings(*person.mother.split()))
        
        # Get children of aunts/uncles (cousins)
        for uncle_aunt in parents_siblings:
            uncle_aunt_person = self.people.get(uncle_aunt)
            if uncle_aunt_person:
                cousins.extend(uncle_aunt_person.children)
        
        return cousins
    
    def print_person_info(self, first_name, last_name):
        person = self.find_person(first_name, last_name)
        if not person:
            print(f"{first_name} {last_name} not found in family tree.")
            return
        
        print("\n" + "="*50)
        print(f"Name: {person.first_name} {person.last_name}")
        print(f"Birthdate: {person.birthdate}")
        print(f"Father: {person.father if person.father else 'Unknown'}")
        print(f"Mother: {person.mother if person.mother else 'Unknown'}")
        print(f"Spouse: {person.spouse if person.spouse else 'None'}")
        print(f"Children: {', '.join(person.children) if person.children else 'None'}")
        print(f"Last known location: {person.last_location if person.last_location else 'Unknown'}")
        if person.death_date:
            print(f"Death date: {person.death_date}")
        else:
            print(f"Contact number: {person.contact_number if person.contact_number else 'Not available'}")
        print("="*50 + "\n")

def main():
    family_tree = FamilyTree()
    
    # Try to load existing data
    family_tree.load_from_file()
    
    while True:
        print("\nFamily Tree Management System")
        print("1. Add a new person")
        print("2. View person details")
        print("3. Find siblings")
        print("4. Find cousins")
        print("5. Save family tree")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            print("\nAdd New Person")
            first_name = input("First name: ").strip()
            last_name = input("Last name: ").strip()
            birthdate = input("Birthdate (YYYY-MM-DD): ").strip()
            
            father = input("Father's full name (leave blank if unknown): ").strip()
            mother = input("Mother's full name (leave blank if unknown): ").strip()
            spouse = input("Spouse's full name (leave blank if none): ").strip()
            
            children = []
            while True:
                child = input("Add child's full name (leave blank to finish): ").strip()
                if not child:
                    break
                children.append(child)
            
            last_location = input("Last known location (country/city): ").strip()
            
            death_date = None
            contact_number = None
            alive = input("Is this person alive? (y/n): ").strip().lower()
            if alive == 'y':
                contact_number = input("Contact number: ").strip()
            else:
                death_date = input("Date of death (YYYY-MM-DD): ").strip()
            
            person = Person(
                first_name=first_name,
                last_name=last_name,
                birthdate=birthdate,
                father=father if father else None,
                mother=mother if mother else None,
                spouse=spouse if spouse else None,
                children=children,
                last_location=last_location,
                contact_number=contact_number,
                death_date=death_date
            )
            
            if family_tree.add_person(person):
                print(f"\n{first_name} {last_name} added to family tree successfully!")
        
        elif choice == "2":
            first_name = input("Enter first name: ").strip()
            last_name = input("Enter last name: ").strip()
            family_tree.print_person_info(first_name, last_name)
        
        elif choice == "3":
            first_name = input("Enter first name: ").strip()
            last_name = input("Enter last name: ").strip()
            siblings = family_tree.get_siblings(first_name, last_name)
            if siblings:
                print(f"\nSiblings of {first_name} {last_name}:")
                for sibling in siblings:
                    print(f"- {sibling}")
            else:
                print(f"\nNo siblings found for {first_name} {last_name}")
        
        elif choice == "4":
            first_name = input("Enter first name: ").strip()
            last_name = input("Enter last name: ").strip()
            cousins = family_tree.get_cousins(first_name, last_name)
            if cousins:
                print(f"\nCousins of {first_name} {last_name}:")
                for cousin in cousins:
                    print(f"- {cousin}")
            else:
                print(f"\nNo cousins found for {first_name} {last_name}")
        
        elif choice == "5":
            family_tree.save_to_file()
        
        elif choice == "6":
            save = input("Do you want to save before exiting? (y/n): ").strip().lower()
            if save == 'y':
                family_tree.save_to_file()
            print("Exiting program...")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()