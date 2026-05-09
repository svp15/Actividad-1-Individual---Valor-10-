horastrabajadas=48
cobroporhora=5000
porcentajederetenciónenlafuente=12.5
porcentajedelsalariobruto=100
salariobruto=horastrabajadas*cobroporhora
retencionenlafuente=porcentajederetenciónenlafuente*salariobruto/porcentajedelsalariobruto
salarioneto=salariobruto-retencionenlafuente
print(f"El salario bruto es: {salariobruto}")
print(f"La retención en la fuente es: {retencionenlafuente}")
print(f"El salario neto es: {salarioneto}")
