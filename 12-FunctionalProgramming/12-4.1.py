# Zadanie 12-4.1 - Pracownicy z nazwiskiem na J (filter)
# Co robi: z listy pracowników wybiera za pomocą filter i lambdy tylko tych,
#          których nazwisko zaczyna się na literę 'J' (Jones, Jackson, Johnson).

employees = ["SMITH Lucy", "JONES Janet", "LEE Jerry",
             "JACKSON Peter", "JOHNSON Rick",
             "LEWIS Terry", "CLARKE Robin"]

emp_J = list(filter(lambda e: e[0] == "J", employees))   # filter - zostawia elementy, dla których lambda daje True

for employee in emp_J:
    print(employee)
