student_id = {'id1': 
   {'name': ['Sara'], 
    'class': ['V'], 
    'subject_integration': ['english, math, science']
   },
   'id2' : {'name' : ['Sahur'],
            'class' : ['V'],
             'subject_integration' : ['english, math, science'] 
   },
   'id1': {'name': ['Sara'], 
    'class': ['V'], 
    'subject_integration': ['english, math, science']
   },
   'id4' : {'name' : ['Soll'],
    'class' : ['V'],
    'subject_integration' : ['english, math, science']
   }
}

res = {}

for key, value in student_id.items():
    if value not in res.values():
        res[key] = value
    
print(res)
   

