from xml.dom.minidom import parse
#Os arquivos da latitude e longetude tem que tá em csv
BancoDocument = parse("map.osm")

for c in BancoDocument.getElementsByTagName("node"):
    atributos = c.getElementsByTagName("tag")
    for j in  atributos:
        if(j.getAttribute('k')== 'amenity'):
            print("Nome:" ,j.getAttribute("v"))
            print('tipo:', j.getAttribute('k'))
            print("longetude:", c.getAttribute("lon"))
            print("latitude:", c.getAttribute("lat"))
    