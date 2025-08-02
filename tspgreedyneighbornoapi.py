#REQUIRES FOLIUM TO BE INSTALLED BEFORE RUNNING: pip install folium
#REQUIRES HAVERSINE TO BE INSTALLED BEFORE RUNNING: pip install haversine
import math
import folium
import haversine
cc={'Abu Dhabi':(24.4539, 54.3773),'Dubai':(25.276987, 55.296249),'Sharjah':(25.3463, 55.4209),'Ajman':(25.4052, 55.5136),'Ras Al Khaimah':(25.8007, 55.9762),'Fujairah':(25.1288, 56.3265),'Umm Al Quwain':(25.5647, 55.5552),'Al Ain':(24.2075, 55.7447),'Kalba':(25.074167, 56.355278),'Dibba Al Fujairah': (25.6181, 56.2724),'Madinat Zayed':(23.5841, 53.7163),'Khor Fakkan':(25.3313, 56.3587),'Al Dhannah':(24.1103, 52.6939),'Gayathi':(23.1436, 53.7715),'Dhaid':(25.2887, 55.8816),'Jebel Ali':(24.9881, 55.0657),'Liwa':(23.0822, 53.7700),'Hatta':(24.7935, 56.1094),'Ar-Rams':(25.8285, 56.0700),'Dibba Al Hisn':(25.6198, 56.2729),'Al Jazirah Al Hamra':(25.6827, 55.7758)
}
#
def fd(coord1,coord2):
    return haversine.haversine(coord1,coord2)
def cr(start,cities):
    uv=cities.copy()
    route=[start]
    current=start
    td=0
    while uv:
        nearest=min(uv,key=lambda city:fd(cc[current],cc[city]))
        td+=fd(cc[current],cc[nearest])
        route.append(nearest)
        current=nearest
        uv.remove(nearest)
    td+=fd(cc[current],cc[start])
    route.append(start)
    return route,td
def create_map(route):
    
    start_coords=cc[route[0]]
    mymap=folium.Map(location=start_coords,zoom_start=7)
    
    for i in range(len(route)):
        city=route[i]
        coords=cc[city]
        folium.Marker(coords,popup=city,tooltip=f'{i+1}.{city}').add_to(mymap)
        if i<len(route)-1:
            next_coords = cc[route[i+1]]
            folium.PolyLine([coords, next_coords], color='red',weight=2.5,opacity=1).add_to(mymap)
    mymap.save('uae_route_map.html')
    print('Map saved as uae_route_map.html. look for it in file explorer, opens a map on your browser.')
if __name__=='__main__':
    print('Available cities:', ', '.join(cc.keys()))
    start=input('Enter the starting city: ').strip()
    cities=input('Enter 5 cities to visit (comma-separated): ').split(',')
    cities=[city.strip() for city in cities if city.strip() in cc and city.strip() != start]
    if start not in cc:
        print('Isnt a UAE city, or you messed up in spelling, check again')
    elif len(cities)!=5:
        print('You must enter exactly 5 valid and different cities.')
    route, distance = cr(start, cities)
    print('Route:',' -> '.join(route))
    print('Total Distance:',round(distance, 2),'km')
    create_map(route)
