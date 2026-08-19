# Predefined dictionary to store family information
families = {
    "sumeyra": {
        "total_members": 6,
        "sons": 3,
        "daughters": 1,
        "sons_name": ["axmed", "suheyl", "amiin"],
        "daughters_name": ["adna"],
        'fn': ["qalid"],
        'mn':['amna']
        
    },
    "cibado": {
        "total_members": 5,
        "sons": 1,
        "daughters": 2,
        "sons_name": ["sacid"],
        "daughters_name": ["samiira", "amina"],
        'fn': ["sadaq"],
        'mn':['maryam']
        
    },
    "munira": {
        "total_members": 3,
        "sons": 1,
        "daughters": 1,
        "sons_name": ["maxamed"],
        "daughters_name": ["canood"],
        'fn': ["majid"],
        'mn':['muna']
    }
}

# Function to look up information about a family
def get_family_information():
    while True:
        family_name = input("soo gali magaca qoyska aad rabtid xogtoda: (sumeyra), (cibado), (munira) or type 'stop' to exit: ").strip().lower()
        
        if family_name == "stop":
            print("Goodbye")
            break
        
        if family_name in families:
            while True:
                info_type = input(f" doro xogta aad ubahanthy inad ka ogatid {family_name} ? (total_members, sons, daughters, sons_name, daughters_name, fn, all_info) or type 'stop' to go back: ").strip().lower()
                
                if info_type == "stop":
                    break
                
                if info_type == "all_info":
                    print(f" xogta qoyska {family_name} oo dhamestiran:")
                    for key, value in families[family_name].items():
                        print(f"{key.replace('_', ' ')}: {value}")
                elif info_type in families[family_name]:
                    print(f"The {info_type.replace('_', ' ')} of the {family_name} family is: {families[family_name][info_type]}")
                else:
                    print(f" {info_type} xogta aad ubahantahy Kuma jirto {family_name} family.")
        else:
            print(f" qoyska{family_name} ka ma tirsano qoysaska xogtoda aan heyno.")
        
        continue_search = input("qoys kale xogtoda inad ogatid made ubahanthy? (yes/no): ").strip().lower()
        if continue_search != "yes":
            print("Goodbye!")
            break

# Call the function to start the program
get_family_information()
