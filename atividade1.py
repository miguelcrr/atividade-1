masculino=feminino=homemganha=mulherganha=x=y=z=futsim=futnao=xganha=yganha=zganha=futsimganha=futnaoganha=0
while True:
    geraçao=input('Geração:').lower()
    sexo=input('Sexo(m ou f): ').lower()
    fut=input('Ja jogou futebol?:').lower()
    copa=input('Brasil vai ganhar a copa?:').upper()
    if geraçao=='x':
        x+=1
        if copa=='SIM':
            xganha+=1
    if geraçao=='y':
        y+=1
        if copa=='SIM':
            yganha+=1
    if geraçao=='z':
        z+=1
        if copa=='SIM':
            zganha+=1
    if fut=='sim':
        futsim+=1
        if copa=='SIM':
            futsimganha+=1
    if fut=='não':
        futnao+=1
        if copa=='SIM':
            futnaoganha+=1
    if sexo=='m':
        masculino+=1
        if copa=='SIM':
            homemganha+=1
    if sexo=='f':
        feminino+=1
        if copa=='SIM':
            mulherganha+=1
    repetir=input('Mais pessoas?(S/N): ').upper()
    if repetir=='N':
        break

genxganha=xganha/x*100
genxperde=100-genxganha
genyganha=yganha/y*100
genyperde=100-genyganha
genzganha=zganha/z*100
genzperde=100-genzganha
hganha=homemganha/masculino*100
hperde=100-hganha
fganha=mulherganha/feminino*100
fperde=100-fganha
simganha=futsimganha/futsim*100
simperde=100-simganha
naoganha=futnaoganha/futnao*100
naoperde=100-naoganha
print('Por geração:')
print('Geração X:',genxganha,'% ganhar,',genxperde,'% perder')
print('Geração Y:',genyganha,'% ganhar,',genyperde,'% perder')
print('Geração Z:',genzganha,'% ganhar,',genzperde,'% perder')
print('Por sexo:')
print('Masculino:',hganha, '% ganhar,', hperde, '% perder')
print('Feminino:', fganha,'% ganhar,', fperde,'% perder')
print('Por prática de futebol:')
print('Sim:',simganha,'% ganhar,',simperde,'% perder')
print('Não:',naoganha,'% ganhar,',naoperde,'% perder')