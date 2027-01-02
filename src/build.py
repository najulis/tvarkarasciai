import json,re,glob,os
OFF={'1862':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Berlynas': 68, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1863':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Berlynas': 68, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1865':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Berlynas': 68, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1866':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Berlynas': 68, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1873':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25, 'Berlynas': 68},'1872':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1871':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25, 'Berlynas': 68},'1869':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25, 'Berlynas': 68},'1868':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25, 'Berlynas': 68},'1879':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1877':{'Pskovas': 8, 'Liepoja': 37, 'Gavieze': 36, 'Priekulė (Latvija)': 35, 'Vaiņode': 34, 'Lūšė': 33, 'Mažeikiai': 32, 'Viekšniai': 31, 'Dabikinė': 31, 'Akmenė': 31, 'Papilė': 30, 'Kuršėnai': 30, 'Šiauliai': 28, 'Radviliškis': 27, 'Baisogala': 26, 'Gudžiūnai': 26, 'Dotnuva': 26, 'Kėdainiai': 25, 'Žeimiai': 25, 'Jonava': 24, 'Gaižiūnai': 24, 'Šeduva': 26, 'Laba': 26, 'Panevėžys': 24, 'Subačius': 22, 'Kupiškis': 21, 'Panemunėlis': 20, 'Rokiškis': 19, 'Obeliai': 18, 'Eglainė': 17, 'Kena': 19, 'Gudagojis': 18, 'Solai': 17, 'Smurgainys': 16, 'Maladečina': 14, 'Minskas': 11, 'Gomelis': -3, 'Rėzeknė': 12, 'Daugpilis': 15, 'Kalkūnai': 15, 'Turmantas': 16, 'Dūkštas': 16, 'Ignalina': 17, 'Švenčionėliai': 17, 'Pabradė': 18, 'Bezdonys': 19, 'Naujoji Vilnia': 20, 'Vilnius': 20, 'Lentvaris': 21, 'Vievis': 22, 'Žasliai': 23, 'Kaišiadorys': 24, 'Pravieniškės': 25, 'Kaunas': 26, 'Mauručiai': 26, 'Kazlų Rūda': 27, 'Pilviškiai': 29, 'Vilkaviškis': 29, 'Virbalis': 30, 'Kybartai': 30, 'Eitkūnai': 31, 'Rūdiškės': 22, 'Valkininkai': 22, 'Varėna': 23, 'Marcinkonys': 24, 'Porečjė': 25, 'Gardinas': 26, 'Balstogė': 29, 'Varšuva': 37, 'Ryga': 25, 'Olaine': 25, 'Jelgava': 25, 'Glūda': 25, 'Bēne': 25, 'Auce': 25, 'Reņģe': 25},'1875':{s:25 for s in ('Ryga','Olaine','Jelgava','Glūda','Bēne','Auce','Reņģe')},'1882':{s:25 for s in ('Ryga','Olaine','Jelgava','Glūda','Bēne','Auce','Reņģe')},'1941':{s:60 for s in ('Klaipėda','Giruliai','Kretingalė','Bajorai','Kalotė','Kopūstai','Lypkiai','Rimkai','Mickai','Dituva','Priekulė','Vilkyčiai','Sakutėliai','Kukorai','Žemaitkiemis','Šilutė','Gaideliai','Juknaičiai','Kūgeliai','Usėnai','Stoniškiai','Rukai','Anužiai','Pagėgiai','Gudai','Geniai','Kamščiai','Griežpelkiai','Lauksargiai','Sovietskas','Černiachovskas','Karaliaučius','Berlynas')},'1913':{'Eitkūnai':61},'1914':{'Eitkūnai':61},'1922':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1923':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1924':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1925':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1926':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1927':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1928':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1930':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1931':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Gryva','Indra','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1932':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Eglainė','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1933':{s:-60 for s in ('Ryga','Jelgava','Meitenė','Liepoja','Daugpilis','Indra','Eglainė','Vaiņode','Priekulė (Latvija)','Purmsāti','Kalēti')},'1934':{s:-60 for s in ('Ryga','Talinas','Reņģe','Liepoja','Daugpilis','Eglainė','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1936':{s:-60 for s in ('Ryga','Talinas','Reņģe','Liepoja','Daugpilis','Eglainė','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti')},'1937':{**{s:-60 for s in ('Ryga','Jelgava','Meitenė','Talinas','Liepoja','Daugpilis','Eglainė','Vaiņode','Priekulė (Latvija)','Purmsāti','Kalēti')}},'1938':{**{s:-60 for s in ('Ryga','Talinas','Reņģe','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti','Liepoja','Eglainė','Daugpilis')}},'1940':{'Gudagojis':-60,'Maskva':-60},'1935':{s:-60 for s in ('Ryga','Talinas','Reņģe','Kazbarai','Vaiņode','Elkuzeme','Priekulė (Latvija)','Purmsāti','Kalēti','Liepoja','Eglainė','Daugpilis')},'1939':{'Meitenė':-60,'Liepoja':-60,'Eglainė':-60,'Elkuzeme':-60,'Purmsāti':-60,'Kalēti':-60,'Vaiņode':-60,'Priekulė (Latvija)':-60,'Ryga':-60,'Talinas':-60,'Daugpilis':-60,'Zemgalė':-60},'2008':{'Karaliaučius':-60,'Černiachovskas':-60,'Maskva':-60,'Smolenskas':-60,'Pskovas':-60,'Sankt Peterburgas':-60,'Suvalkai':60,'Balstogė':60,'Varšuva':60},'2016':{'Suvalkai':60,'Balstogė':60,'Varšuva':60},'2017':{'Karaliaučius':-60,'Černiachovskas':-60,'Maskva':-60,'Smolenskas':-60,'Pskovas':-60,'Sankt Peterburgas':-60,'Gudagojis':-60,'Maladečina':-60,'Minskas':-60,'Vitebskas':-60,'Polockas':-60,'Suvalkai':60,'Balstogė':60,'Varšuva':60},'2018':{'Suvalkai':60,'Balstogė':60,'Varšuva':60},'2019':{'Karaliaučius':-60,'Černiachovskas':-60,'Maskva':-60,'Smolenskas':-60,'Pskovas':-60,'Sankt Peterburgas':-60,'Gudagojis':-60,'Maladečina':-60,'Minskas':-60,'Vitebskas':-60,'Polockas':-60,'Suvalkai':60,'Balstogė':60,'Varšuva':60},**{k:{s:60 for s in 'Suvalkai,Augustavas,Balstogė,Varšuva,Radomas,Kelcai,Krokuva,Poznanė,Stargardas,Ščecinas,Žalioji Gura,Berlynas,Viena'.split(',')} for k in('2009','by2009','2010','2011','by2011','2012','by2012','2013','by2013','2023','2024','2025','2026','2027')}}
OFF['1861']=OFF['1862'];OFF['1880']=OFF['1879'];OFF['1887']=OFF['1888']={**{k:25 for k in ('Ryga','Jelgava','Auce')},'Eitkūnai':31};OFF['1911']={'Eitkūnai':61,'Berlynas':61};OFF['1874']=OFF['1876']={**OFF['1862']};OFF['1883']={k:25 for k in ('Ryga','Jelgava','Mažeikiai')};OFF['1878']={**OFF['1862']};OFF['1890']={'Berlynas':68,'Karaliaučius':39,'Eitkūnai':30};OFF['1895']={'Ryga':25,'Jelgava':25,'Mažeikiai':32};OFF['1896']={'Berlynas':61,'Karaliaučius':61,'Eitkūnai':61};OFF['1889']={'Berlynas':68};OFF['1899']=OFF['1900']=OFF['1902']={'Eitkūnai':61,'Berlynas':61};OFF['1870']={**OFF['1862']};OFF['1881']={**OFF['1862']};OFF['1909']=OFF['1910']={'Eitkūnai':61,'Berlynas':61}
for _o in OFF.values():
    if _o.get('Gomelis')==-3: _o.update({'Snovskas':-7,'Bachmačas':-10,'Romnai':-13})
AL={'Slikiai':'Lukšiai','Ruveliai':'Rūveliai','Ruweli':'Rūveliai','Nausėda':'Nausėdai','Ditava':'Dituva','Smurgi':'Smurgiai','Nowy Dwor':'Naujadvaris','Luksze':'Toliočiai','Toločiai':'Toliočiai','Grobin':'Grobiņa','Abgulden':'Apgulde','Tilžė':'Sovietskas','Litiškis':'Likiškiai','Pailgė':'Pailgis','Kertupis':'Karčiupis','Voronovas':'Varanavas','Pariečė':'Porečjė','Duseikiai':'Dūseikiai','Amaliai|1901':'Amaliai (Šiauliai)','Amaliai|1916':'Amaliai (Šiauliai)','Amaliai|1922':'Amaliai (Šiauliai)','Leningradas':'Sankt Peterburgas','Šilutė ':'Šilutė','Riga':'Ryga','Liepāja':'Liepoja','Priekule':'Priekulė (Latvija)','Priekulė|1922':'Priekulė (Latvija)','Dabikinė':'Akmenė','Kretinga I':'Kretinga','Virbalis':'Kybartai','Kaliningradas':'Karaliaučius','Oro uostas':'Vilniaus oro uostas','Daugavpils':'Daugpilis','Torņakalns':'Torņakalns'}
OFF['1938']={**OFF.get('1938',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1938
OFF['1937']={**OFF.get('1937',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1937
OFF['1936']={**OFF.get('1936',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1936
OFF['1935']={**OFF.get('1935',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1935
OFF['1934']={**OFF.get('1934',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1934
OFF['1933']={**OFF.get('1933',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1933
OFF['1932']={**OFF.get('1932',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1932
OFF['1931']={**OFF.get('1931',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1931
OFF['1930']={**OFF.get('1930',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1930
OFF['1929']={**OFF.get('1929',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1929
OFF['1928']={**OFF.get('1928',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1928
OFF['1927']={**OFF.get('1927',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1927
OFF['1926']={**OFF.get('1926',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1926
OFF['1925']={**OFF.get('1925',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1925
OFF['1924']={**OFF.get('1924',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1924
OFF['1923']={**OFF.get('1923',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1923
OFF['1922']={**OFF.get('1922',{}),**{s:-60 for s in ('Zemgalė','Daugpilis','Ryga','Talinas')}} #OFFP 1922
OFF['2004']=OFF['2002']={k:v for k,v in OFF['2008'].items() if k not in('Karaliaučius','Černiachovskas')}
OFF['2005']={**OFF['2008'],'Gusevas':-60}
OFF['2007']={**OFF['2005'],**{k:-60 for k in ('Brianskas','Kurskas','Voronežas','Krasnodaras','Sočis','Adleris','Tula','Penza','Samara','Ufa','Čeliabinskas')}}
OFF['2006']=OFF['2007'];OFF['2003']={k:v for k,v in OFF['2007'].items() if k not in('Karaliaučius','Černiachovskas','Gusevas')}
OFF['2001']={**OFF['2002'],'Novorosijskas':-60,'Augustavas':60}
OFF['1985']=OFF['1982']=OFF['1980']=OFF['1981']=OFF['1979']=OFF['1978']=OFF['1977']=OFF['1976']=OFF['1975']=OFF['1974']=OFF['1971']=OFF['1972']=OFF['1973']=OFF['1969']=OFF['1967']=OFF['1966']=OFF['1965']={k:120 for k in ('Varšuva','Balstogė','Kuźnica','Poznanė','Berlynas')}
OFF['1963']=OFF['1962']=OFF['1964']={'Varšuva':60,'Balstogė':60,'Kuźnica':60,'Poznanė':60,'Berlynas':120}
OFF['1920']={'Eitkūnai':60}
OFF['1905']={k:61 for k in ('Eitkūnai','Berlynas','Viena')}
for _y in ('1912','1913'): OFF[_y]={**OFF.get(_y,{}),'Berlynas':61}
OFF['1914']={'Eitkūnai':0,'Berlynas':61}
OFF['1957']=OFF['1958']=OFF['1959']=OFF['1960']={'Varšuva':60,'Balstogė':60,'Kuźnica':60,'Poznanė':60,'Berlynas':120}
OFF['1987']=OFF['1988']=OFF['1986']={**OFF['1985'],'Sokulka':120,**{s:120 for s in('Budapeštas','Debrecenas','Praha','Olomoucas','Košicė')},'Bukareštas':60,'Sofija':60}
OFF['1984']=OFF['1983']=OFF['1986']
OFF['1990']={**{s:-60 for s in 'Maskva,Smolenskas,Minskas,Maladečina,Gudagojis,Sankt Peterburgas,Pskovas,Gardinas,Baranovičiai,Luninecas,Sarny,Lvivas,Černivcai,Kyjivas,Lyda,Vitebskas,Polockas,Truskavecas,Benekainys,Bastūnai,Gūdai,Odesa,Chersonas,Gomelis,Charkivas,Krasnodaras,Sočis,Adleris,Simferopolis,Zaporižia,Novorosijskas,Tula,Penza,Samara,Ufa,Čeliabinskas,Saratovas,Suchiničiai,Tambovas,Postavai'.split(',')},**{s:60 for s in 'Varšuva,Balstogė,Poznanė,Berlynas'.split(',')}}
_cc={}
for m in re.finditer(r"\['([^']+)','[^']+','([^']+)'\]",re.search(r'const CC=.*',open('app.js').read())[0]):
    for q in m[2].split(','): _cc[q]=m[1]
OFF['1990']={'Smurgainys':-60,**{q:-60 for q,c in _cc.items() if c in('Baltarusija','Rusija','Ukraina')},**OFF['1990'],**{s:60 for s in('Budapeštas','Debrecenas','Praha','Olomoucas','Košicė','Hanoveris')}}
OFF['1989']={**{q:-60 for q,c in _cc.items() if c in('Baltarusija','Rusija','Ukraina')},**OFF['1990']}
RU=dict.fromkeys(['Karaliaučius','Baltijskas','Železnodorožnas','Černiachovskas','Gusevas','Maskva','Smolenskas','Pskovas','Sankt Peterburgas','Brianskas','Kurskas','Voronežas','Krasnodaras','Sočis','Adleris','Tula','Penza','Samara','Ufa','Čeliabinskas','Suchiničiai','Nesterovas'],-60)
for _y in('2024','2025','2026','2027'): OFF[_y]={**OFF[_y],**dict.fromkeys('Trakiškė,Sokulka,Dambrava,Lapos,Šepetovas,Čyževas,Malkinia,Lochuvas,Tluščius,Volominas,Opočnas,Vloščova,Mechuvas,Piasečnas,Varka,Skaržyskas-Kamena,Suchedniovas,Jendžejuvas,Sendzišovas,Sochačevas,Lovičius,Kutnas,Kolas,Koninas,Slupca,Vžesnia,Svažendzas,Šamotulai,Vronkos,Kšyžas,Dobegnevas,Choščnas'.split(','),60)}
for _y in('2009','2010','2011','2012','2013'): OFF[_y]={**OFF.get(_y,{}),**RU}
OFF['2015']={**OFF.get('2015',{}),**RU,**dict.fromkeys(['Gudagojis','Maladečina','Minskas','Polockas','Vitebskas'],-60)}
OFF['2014']={**RU}
OFF['2020']={**RU,**dict.fromkeys(['Gudagojis','Maladečina','Minskas'],-60)};OFF['2020']['Balstogė']=60
OFF['1994']={**{q:-60 for q,c in _cc.items() if c=='Rusija'},'Budapeštas':60,'Maskva':-60,'Smolenskas':-60,'Pskovas':-60,'Sankt Peterburgas':-60,'Suvalkai':60,'Balstogė':60,'Varšuva':60}
OFF['1995']={**OFF['1994'],'Poznanė':60,'Berlynas':60}
OFF['1997']={**OFF['1995'],'Augustavas':60}
OFF['1996']=OFF['1997']
_p=dict.fromkeys(['Varšuva','Balstogė','Augustavas'],60)
OFF['1991']=_p;OFF['1992']={**_p,'Sankt Peterburgas':-60};OFF['1993']={**_p,'Suvalkai':60,'Sankt Peterburgas':-60}
OFF['1998']={'Gardinas':-60,'Ryga':-60,'Talinas':-60};OFF['1999']={'Gardinas':-60,'Porečjė':-60};OFF['2000']={'Gardinas':-60}
for _y,_l in(('1993',['Maskva','Smolenskas','Pskovas','Adleris','Novorosijskas','Čeliabinskas']),('1995',['Adleris','Čeliabinskas'])): OFF[_y]={**OFF[_y],**dict.fromkeys(_l,-60)}
_ru=dict.fromkeys(['Maskva','Smolenskas','Pskovas','Sankt Peterburgas','Tula','Penza','Samara','Ufa','Čeliabinskas','Suchiničiai'],-120)
_kl=dict.fromkeys(['Karaliaučius','Černiachovskas','Gusevas','Nesterovas'],-60)
_by=dict.fromkeys('Minskas,Maladečina,Gudagojis,Gomelis,Benekainys,Lyda,Baranovičiai,Luninecas,Sarny,Rivnė,Zdolbunivas,Lvivas,Ivano-Frankivskas,Černivcai,Charkivas'.split(','),-60)
for _y in('1998','1999','2000'): OFF[_y]={**OFF[_y],**_ru,**_kl,**_by,**({} if _y=='2000' else {'Rėzeknė':-60,'Daugpilis':-60})}

OFF['1998']={**{q:-60 for q,c in _cc.items() if c in('Baltarusija','Ukraina','Latvija')},**dict.fromkeys(['Jelgava','Smurgainys','Znamenskas','Gvardeiskas'],-60),'Luga':-120,'Ostrovas':-120,**OFF['1998']}
for _y,_k in(('1999',('Baltarusija','Ukraina','Latvija')),('2000',('Baltarusija','Ukraina'))): OFF[_y]={**{q:-60 for q,c in _cc.items() if c in _k},**dict.fromkeys(['Smurgainys','Znamenskas','Gvardeiskas'],-60),'Luga':-120,'Ostrovas':-120,**OFF[_y]}
OFF['1929']={**OFF['1928'],**OFF['1929']}
# Soviet clocks: two hours ahead of Greenwich until June 1930, then three; Lithuania and Poland kept Central European time
for _y in range(1924,1940):
    _q=str(_y);OFF[_q]={**dict.fromkeys(['Maskva','Sankt Peterburgas','Minskas','Radoškovičiai'],-60 if _y<=1930 else -120),**OFF.get(_q,{})}
OFF['1940']={'Maskva':-120,**OFF.get('1940',{})}
# carriages beyond the main junctions keep the clock of their country
for _y in range(2002,2021):
    _o=OFF.get(str(_y),{})
    for _k,_n in(('Maskva','Rusija'),('Minskas','Baltarusija'),('Balstogė','Lenkija')):
        if _k in _o: OFF[str(_y)]=_o={**{q:_o[_k] for q,c in _cc.items() if c==_n},**_o}
Y={}
def pad(x): 
    x=x.strip()
    if x in('','-','–'): return ''
    if x=='?': return x  # stoja, bet šaltinis laiko nenurodo
    m=re.fullmatch(r'(\d\d?):(\d\d)',x); assert m,x
    return f'{int(m[1]):02d}:{m[2]}'
# trains whose carriages did not run through ("Tiesioginiai vagonai" lists of the books): cut where people changed
E_,K_,C_,T_,R_,D_='Eitkūnai','Kybartai','Černiachovskas','Sovietskas','Ryga','Daugpilis'
SPL={'1929':{'23':K_,'24':K_},'1930':{'23':K_,'24':E_},'1931':{'3':D_,'4':D_,'23':K_,'24':E_,'157':C_},'1932':{'32':E_,'23':K_,'24':E_,'157':C_},'1933':{'3':D_,'4':D_,'32':E_,'156':C_},
'1934':{'1':R_,'2':R_,'32':E_,'124':E_,'123':K_,'91':T_,'94':T_,'157':C_},'1935':{'12':R_,'21':R_,'223':K_,'224':E_,'32':E_,'191':T_,'93':T_,'192':T_,'94':T_,'95':C_},
'1936':{'11':R_,'12':R_,'21':R_,'223':K_,'224':E_,'32':E_,'191':T_,'192':T_,'258':T_,'95':C_},'1937':{'11':R_,'21':R_,'32':E_,'91':T_,'92':T_,'93':T_,'94':T_,'258':T_,'95':C_},
'1938':{'11':R_,'12':R_,'18':R_,'32':E_,'91':T_,'92':T_,'93':C_,'94':C_},'1940':{'9':'Gudagojis','10':'Gudagojis'},'1941':{'17':'Tauragė','18':'Tauragė','45':'Gudagojis','46':'Gudagojis'}}
DONE=set();LTS={'Kaunas','Šiauliai','Klaipėda','Radviliškis','Pagėgiai','Vilnius','Šilutė'}
def later(st,r,k,off):
    """the running days of the part from station k on: moved by the midnights the first part passes"""
    if not re.fullmatch('[1-7]{1,6}',r[1] or ''): return r[1]
    p=f=None
    for i,x in enumerate(r[2][:k+1]):
        for q in x.split('/') if x else []:
            if q=='?': continue
            a=int(q[:-3])*60+int(q[-2:])+off.get(st[i],0)
            if p is not None:
                while a<p-0.5: a+=1440
                if i in r[3] and q==x.split('/')[0]: a+=1440
            else: f=int(q[:-3])*60+int(q[-2:])+off.get(st[i],0)
            p=a
    if p is None: return r[1]
    # days are those of the local clock at both ends
    d=int((p-off.get(st[k],0))//1440)-int((f-off.get(next(st[i] for i,x in enumerate(r[2]) if x and x!='?'),0))//1440)
    return ''.join(sorted(str((int(c)-1+d)%7+1) for c in r[1]))
def split(y,st,r,off={}):
    s=SPL.get(y,{}).get(r[0])
    if not s or s not in st: return [r]
    k=st.index(s);w=r[2]
    if k>=len(w) or not w[k] or not any(w[:k]) or not any(w[k+1:]): return [r]
    DONE.add((y,r[0]));A=w[k].split('/')
    a=[r[0],r[1],w[:k]+[A[0]],[i for i in r[3] if i<=k]];b=[r[0],later(st,r,k,off),['']*k+[A[-1]]+w[k+1:],[i for i in r[3] if i>k]]
    lt=lambda v:any(x and n in LTS for n,x in zip(st,v))
    if lt(a[2])==lt(b[2]): print('SPLIT?',y,r[0],s)
    (b if lt(a[2]) else a)[0]='–'
    return [a,b]
# before 1915 the Russian line was broad gauge and the Prussian one standard: westbound people changed at Eitkunai, eastbound at Kybartai;
# newspapers of 1874-1902 print connections in one column: the Liepaja train went on to Vilnius and Romny, other directions meant a change;
# 1921-1939 the line from Warsaw was standard gauge to Zemgale, Riga-Daugavpils and Riga-Tallinn broad gauge
def cuts(y,st,r):
    w=r[2]+['']*(len(st)-len(r[2]));U=[n for n,x in zip(st,w) if x];o=[]
    def cut(s,A,B,pick=None):
        if s in U and U[0]!=s and U[-1]!=s:
            i=U.index(s);l,q=set(U[:i]),set(U[i+1:])
            if l&A and q&B or l&B and q&A: o.append(s)
    Yr=int(y[:4]);RU={K_,'Vilkaviškis','Kazlų Rūda','Kaunas','Kaišiadorys','Vilnius'};DE=set()
    if Yr<=1914:
        if E_ in U:
            i=U.index(E_);bef,aft=set(U[:i]),set(U[i+1:])
            if bef&RU and aft: o.append(E_)
            elif aft&RU and bef: o.append(K_ if K_ in U and U[-1]!=K_ else '' if K_ in U else E_)
        cut('Varšuva',{'Vilnius','Balstogė'},{'Viena'})
        if r[0]=='–' and Yr<=1902:
            L_={'Liepoja','Šiauliai','Mažeikiai'}
            cut('Mažeikiai',{'Jelgava',R_},{'Liepoja','Šiauliai','Radviliškis','Kaišiadorys'})
            cut(R_,{'Jelgava','Mažeikiai'},{'Sankt Peterburgas','Pskovas',D_,'Valga'})
            cut('Kaišiadorys',L_|{'Radviliškis',R_},{'Kaunas',K_,E_})
            cut('Radviliškis',L_,{'Kalkūnai',D_,'Panevėžys','Sankt Peterburgas'})
            cut(D_ if D_ in U else 'Kalkūnai',{'Radviliškis','Panevėžys'},{'Sankt Peterburgas','Pskovas','Rėzeknė'})
            if y=='1890': cut('Baranovičiai',{'Vilnius'},{'Luninecas'}) if any(st[i]=='Baranovičiai' and x[:2]!=x[6:8] and '/' in x and abs(int(x[6:8])-int(x[:2]))>1 for i,x in enumerate(w)) else 0
    elif 1919<=Yr<=1940:
        cut('Zemgalė',{'Turmantas'},{D_,R_});cut(R_,{'Kaunas','Šiauliai','Vilnius',D_,'Jelgava'},{'Talinas','Valga','Valmiera'})
    elif Yr>=1992:
        if r[0] in('093','094','91001/194','193/91002'): o.append('Šeštokai')
        if r[0]=='140/32': o.append('Mockava')
    return [s for s in U if s in o]
def split2(y,st,r,off={}):
    if r[0]=='–!': r[0]='–';return [r]  # the source says the carriages ran through
    out=[];CUT_=cuts(y,st,r)
    for s in CUT_:
        k=st.index(s);w=r[2];A=w[k].split('/')
        a=[r[0],r[1],w[:k]+[A[0]],[i for i in r[3] if i<=k]];r=[r[0],later(st,r,k,off),['']*k+[A[-1]]+w[k+1:],[i for i in r[3] if i>k]]
        out.append(a);NS.append((y,r[0],s))
    out.append(r)
    if CUT_:
        lt=[any(x and n in LTS for n,x in zip(st,v[2])) for v in out]
        if any(lt):
            for v,q in zip(out,lt):
                if not q: v[0]='–'
    return out
NS=[]
def add(y,t,src,p,st,tr,of=None,dp=None):
    raw=st; st=[AL.get(s+'|'+y,AL.get(s,s)) for s in st]
    # merge neighbours with the same name
    keep=[i for i in range(len(st)) if i==0 or st[i]!=st[i-1]]
    out=[]
    for no,days,v in tr:
        plus=[i for i,x in enumerate(v) for _ in range(len(x)-len(x.lstrip('+')))]; v=[x.lstrip('+') for x in v]
        assert len(v)<=len(st),(y,t,no,len(v),len(st))
        v=[('/'.join(pad(q) for q in x.split('/')) if x and x not in'-–' else '') for x in v]; v+=['']*(len(st)-len(v))
        w=[]
        for n,i in enumerate(keep):
            j=keep[n+1] if n+1<len(keep) else len(st)
            c=[x for x in v[i:j] if x]
            w.append('' if not c else c[0] if len(c)==1 else c[0].split('/')[0]+'/'+c[-1].split('/')[-1])
        while w and w[-1]=='': w.pop()
        pk=[n for n,i in enumerate(keep) for q in plus if i<=q<(keep[n+1] if n+1<len(keep) else len(st))]
        out.append([no,days,w,pk])
        off={**OFF.get(y,{}),**(of or {})};prev=None;first=None
        for s,x in zip([st[i] for i in keep],w):
            for q in x.split('/') if x else []:
                if q=='?': continue
                h,m=q.split(':');a=int(h)*60+int(m)+off.get(s,0)
                if prev is None: prev=first=a;continue
                while a<prev-0.5: a+=1440
                if a-prev>330 and not plus: print('GAP',y,t,no,s,x,a-prev)
                prev=a
    # drop stations no train of the table uses
    out=[q for r in out for q in split(y,[st[i] for i in keep],r,{**OFF.get(y,{}),**(of or {})})]
    out=[q for r in out for q in split2(y,[st[i] for i in keep],r,{**OFF.get(y,{}),**(of or {})})]
    names=[st[i] for i in keep];old=[raw[i] if raw[i]!=st[i] and raw[i] in('Dabikinė','Virbalis','Slikiai') else '' for i in keep]
    u=[k for k in range(len(names)) if any(len(o[2])>k and o[2][k] for o in out)]
    tr=[[a,b,[c[k] if k<len(c) else '' for k in u]] for a,b,c,_ in out]
    for r,o in zip(tr,out):
        if o[3]: r.append([u.index(k) for k in o[3]])
    Y.setdefault(y,[]).append({'t':t,'s':src,'p':p,'st':[names[k] for k in u],'o':[old[k] for k in u] if any(old[k] for k in u) else 0,'tr':tr,**({'of':of} if of else {}),**({'dp':dp} if dp else {})})
for f in ['1861','1862','1863','1864','1865','1866','1868','1869','1870','1871','1872','1873','1874','1875','1876','1877','1878','1879','1880','1881','1882','1883','1884','1885','1886','1887','1888','1889','1890','1891','1892','1893','1894','1895','1896','1897','1898','1899','1900','1901v','1902','1903','1904','1905','1906','1907','1908','1909','1910','1911','1912','1913','1914','1916','1917','1919p','1920','1920p','1921','1922','1922p','1923','1923p','1924','1924p','1925','1925p','1926','1926p','1927','1927p','1928','1928p','1929','1929p','1930','1930p','1931','1931p','1932','1932p','1933','1933p','1934','1934p','1935','1935p','1936','1936p','1937','1937p','1938','1938p','1939','1939k','1939p','1940','1941','lv1941','1941k','1942','1943','1944','1945','1946','1947','1948','1949','1950','1951w','1957','1958','1959','1960','1961','1962','1963','1964','1965','uk1966','1967','1968','1969','1971p','uzn1971','1972','uk1972','1973','uk1973','1974','1975','1976','1977','1978','1979','1980','1981','1982','1983','1984','1985','1986','1987','1988','1989','lv1989','1990','ok1990','pl1991','od1991','mb1991','okt1991','gr1991','lv1986u','pd1979','pd1982','1992','f1992','2000','f2014','f2012','f2013','f2020','pl1992','pl1993','rc1993','uk1993','1994','1995','rc1995','1996','by1994','by1996','rc1996','1997','rc1997','pl1998','rc1998','u1998','pl1999','rc1999','u1999','pl2000','rc2000','u2000','2001','by2001','2002','by2002','2003','lv2003','2004','lv2004','2005','lv2005','2006','lv2006','2007','2008','2009','by2009','rc2009','2010','rc2010','2011','by2011','rc2011','2012','by2012','rc2012','2013','by2013','rc2013','2014','by2014','rc2014','2015','rc2015','2016','2017','2018','2019','2020','lt2020','by2016','by2017','by2018','by2019','by2020','2021','lt2021','2022','2023','2024l','2025l','2026h','2026l','2026t','kgd1996']:
    cur=None
    def flush():
        if cur: add(*cur)
    if f=='2026t': y='2027'
    for l in open(f'{f}.txt'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0:2]=='Y ': y=l[2:];continue
        if l[0:2]=='S ': S=l[2:];continue
        if l[0:2]=='T ':
            flush();t,p=l[2:].split('|');cur=[y,t,S,p,[],[]]
        elif l[0:2]=='@ ': cur[4]=l[2:].split(';')
        # O: clock differences of this table only; D: journeys between these stations are left to the year's own book
        elif l[0:2]=='O ': cur+=[{q.split('=')[0]:int(q.split('=')[1]) for q in l[2:].split(';')}]
        elif l[0:2]=='D ': cur+=[None]*(7-len(cur))+[[g.split(';') for g in l[2:].split('|')] if '|' in l else l[2:].split(';')]
        else:
            h,v=l.split(': ',1);n=h.split(' ')
            cur[5].append((n[0],n[1] if len(n)>1 else '',v.split()))
    flush()
T=json.load(open('base/new.json'))['T']
skip={'vilnius-1990','vilnius-1996','klaipeda-1996'}
def lab(l):
    m=re.match(r'(19\d\d) (?:Nr\.|No\.)\s*(.*)',l)
    if m: return m[1],m[2]
    if re.fullmatch(r'19\d\d',l): return l,'–'
    return None,re.sub(r'^\D+','',l)
for k,t in T.items():
    if k in skip: continue
    for way in('dn','up'):
        st=[s[0] for s in t['st']]
        if way=='up': st=st[::-1]
        by={}
        for tr in t[way]:
            y,n=lab(tr[0]);y=y or t['y'][:4]
            if (k=='riga-1992' and y=='1996'): continue
            if y=='2026': y='2027'
            if y in('1989','1987','1922','1923','1929','1939','1947','1980','1982'): continue
            by.setdefault(y,[]).append((n,'',tr[1]))
        for y,trs in by.items():
            used=[s for i,s in enumerate(st) if any(i<len(v) and v[i] for _,_,v in trs)]
            m=[s for s in used if s in('Vilnius','Kaunas','Radviliškis','Šiauliai','Mažeikiai','Jelgava','Klaipėda','Virbalis','Kaišiadorys')]
            ends=[used[0]]+[s for s in m if s not in(used[0],used[-1])]+[used[-1]]
            nm=lambda s:{'Riga':'Ryga','Liepāja':'Liepoja','Virbalis':'Kybartai'}.get(s,s)
            ends=[nm(e) for i,e in enumerate(ends) if e not in ends[:i]]
            add(y,' – '.join(ends),t['s'],'',st,trs)
# on which days a train ran, in words (dienos.txt)
NT={}
for l in open('dienos.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    y_,n_,lt_,en_=l.rstrip('\n').split('|');sp_=2 if n_[0]=='~' else n_[0]=='*'
    for y in y_.split():
        for n in n_.strip('*~').split(): NT[y,n]=[lt_,en_,sp_]
used=set()
for y in Y:
    for t in Y[y]:
        for r in t['tr']:
            # "71>Druskininkai" / "72<Druskininkai": the note is for the train of this number to / from that station only; "355@07:30": leaving its first station at that time
            m_=re.sub(r'^[A-Z]*0*|\*$','',r[0])
            k_=next((k for k in((y,m_+'@'+str(r[2][0] if r[2] else '')),(y,m_+'>'+t['st'][-1]),(y,m_+'<'+t['st'][0]),(y,m_)) if k in NT),None)
            if not k_: continue
            q=NT[k_]
            if q[2]==2 and not(r[1]=='*' or r[0][-1]=='*'): continue
            used.add(k_)
            if q[2] and (r[1] or '1234567')=='1234567': r[1]='*'
            while len(r)<4: r.append([])
            r.append(q[:2])
print('NOTES unused',sorted(set(NT)-used))
if os.environ.get('DN'):
    for y in Y:
        q=sorted({r[0] for t in Y[y] for r in t['tr'] if '*' in str(r[1])+r[0] and len(r)<5})
        if q: print('DN',y,*q)

# timetables still in force in the next calendar year: Vilnius-Kaunas trains only
import copy
CAR=[('1985','1986','1985-06-02','1986-05-31',0),('1988','1989','1988-05-29','1989-05-27',-60),('1990','1991','1990-05-27','1991-05-25',0),('1991','1992','1991-06-02','1992-05-30',0),('1992','1993','1992-05-31','1993-05-22',0),('1994','1995','1994-05-29','1995-05-27',0),('1996','1997','1996-06-02','1997-05-31',0),('2008','2009','2008-05-25','2009-05-30',0),('2010','2011','2010-05-30','2011-05-28',0),('2013','2014','2013-05-26','2014-05-31',0),('2016','2015','2015-12-13','',0)]
def sh(x,d):
    if not d or not x: return x
    r=[]
    for q in str(x).split('/'):
        h,m=q.split(':');a=(int(h)*60+int(m)+d)%1440;r.append('%02d:%02d'%(a//60,a%60))
    return '/'.join(r)
nz=lambda x:re.sub(r'^[A-Z]*0*','',x).strip('*')
OK={'Vilnius','Kaunas','Naujoji Vilnia','Elektrodepas','Kena','Kybartai'}
DP14=[]
for a,b,f,u,d in CAR:
    n=0
    for t in list(Y[a]):
        st=t['st']
        if a=='1991' and t.get('cy') or 'Vilnius' not in st or 'Kaunas' not in st: continue
        if a not in('1990','1991') and not(st[0] in OK and st[-1] in OK): continue
        i,j=st.index('Vilnius'),st.index('Kaunas')
        c=copy.deepcopy(t);c['tr']=[r for r in c['tr'] if max(i,j)<len(r[2]) and r[2][i] and r[2][j]]
        have={r[0] for q in Y.get(b,[]) if 'Vilnius' in q['st'] and 'Kaunas' in q['st'] for r in q['tr']}-{x[0] for x in c['tr']}|{r[0] for q in Y.get(b,[]) if not q.get('cy') and 'Vilnius' in q['st'] and 'Kaunas' in q['st'] for r in q['tr']}
        if b=='2014':  # the 2014 list gives end times only: keep the 2013 stops for the stations between
            w=copy.deepcopy(c);w['tr']=[r for r in w['tr'] if i<j or nz(r[0]) in {nz(h) for h in have}]
            if w['tr']: w['cy']=[f,u];w['dp']=['Kaunas','Vilnius'];DP14.append(w)
        c['tr']=[r for r in c['tr'] if nz(r[0]) not in {nz(h) for h in have} and not(b=='2014' and i<j)]
        if not c['tr']: continue
        for r in c['tr']: r[2]=[sh(x,d) for x in r[2]]
        c['cy']=[f,u];n+=len(c['tr']);Y.setdefault(b,[]).append(c)
    print('carry',a,b,n)
# the rest of the lines of a timetable still in force in the next calendar year
CAR2=[c for c in CAR if c[:2]!=('2013','2014')]+[('1914','1915','1914-09-01','1915-04-18',0),('1917','1918','1917-11-01','1918',0),('1965','1966','1965-05-30','1967',0),('1963','1964','1963-05-26','1964-05-30',0),('1979','1980','1979-05-27','1980-05',0),('1980','1981','1980','1981-05-30',0),('1981','1982','1981-05-31','1982-05',0),('1982','1983','1982','1983-05-28',0),('1983','1984','1983-05-29','1984-05',0),('1984','1985','1984','1985-06-01',0),('1987','1988','1987','1988-05-28',0),('1967','1968','1967','1969',0),('1969','1970','1969','1971',0),('1969','1971','1969','1971',0),('1971','1972','1971-05-30','1972-05',0),('1974','1975','1974-05-26','1975-05-31',0),('1976','1977','1976-05-30','1977-05-21',0),('1977','1978','1977-05-22','1978-05-27',0),('1978','1979','1978-05-28','1979-05-26',0),('1986','1987','1986-06-01','1987-05-30',0),('1989','1990','1989-05-28','1990-05-26',0),('1997','1998','1997-06-01','1998-05-23',0),('1998','1999','1998-05-24','1999-05-29',0),('1999','2000','1999-05-30','2000-05-27',0),('2013','2014','2013-05-26','2014-02-23',0)]
CAR2.sort(key=lambda c:c[1])
mn=lambda x:int(x[:2])*60+int(x[3:5])
def mid(r,st,s,k):
    i=st.index(s) if s in st else -1
    if i<0 or i>=len(r[2]) or not r[2][i]: return None
    return mn(r[2][i].split('/')[k])
FOR={q for m in re.finditer(r"\['([^']+)','[^']+','([^']+)'\]",re.search(r'const CC=.*',open('app.js').read())[0]) for q in m[2].split(',')};y0=''
nz=lambda x:'/'.join(re.sub(r'^[A-Z]*0*','',p).strip('*') for p in x.split('/'))
def same(st,r,q,x):
    """is train r (stations st) already there as train x of table q?"""
    r,x=[[v[0],v[1],['' if i=='?' else i for i in v[2]]] for v in(r,x)]
    A=[s for i,s in enumerate(st) if i<len(r[2]) and r[2][i]];B={s for i,s in enumerate(q['st']) if i<len(x[2]) and x[2][i]}
    C=[s for s in A if s in B]
    ex=[s for i,s in enumerate(q['st']) if i<len(x[2]) and x[2][i]]
    if y0 and len(nz(r[0]))==len(nz(x[0]))==3 and (A[0] in FOR or A[-1] in FOR) and (ex[0] in FOR or ex[-1] in FOR):
        if nz(r[0])==nz(x[0]) and (A[0]==ex[0] or A[-1]==ex[-1]): return True
        du=lambda q,S,p,z:(mid(q,S,z,0)-mid(q,S,p,-1))%1440
        if len(C)>1 and ex.index(C[0])<ex.index(C[-1]) and (nz(r[0])[0]=='6')==(nz(x[0])[0]=='6') and du(r,st,C[0],C[-1])*2>=min(du(r,st,A[0],A[-1]),du(x,q['st'],ex[0],ex[-1])) and all(min((d:=abs(mid(r,st,s,k)-mid(x,q['st'],s,k))),1440-d)<=75 for s,k in((C[0],-1),(C[-1],0))): return True
    if len(C)<2 or q['st'].index(C[0])>q['st'].index(C[-1]): return False
    n,m=nz(r[0]),nz(x[0])
    if set(n.split('/'))&set(m.split('/'))-{'','–'}: return True
    if y0 and (A[0],A[-1])==next(((B0[0],B0[-1]) for B0 in [[s for i,s in enumerate(q['st']) if i<len(x[2]) and x[2][i]]]),0) and (A[0] in FOR or A[-1] in FOR):
        if y0 in('2009','2011','2015') or all(min((d:=abs(mid(r,st,s,k)-mid(x,q['st'],s,k))),1440-d)<=60 for s,k in((A[0],-1),(A[-1],0))): return True
    if (C[0],C[-1]) not in((A[0],A[-1]),(ex[0],ex[-1])): return False
    tol=35 if '–' in(n,m) or not n or not m else 9
    return all(min((d:=abs(mid(r,st,s,k)-mid(x,q['st'],s,k))),1440-d)<=tol for s,k in((C[0],-1),(C[-1],0)))
DPX=[]
for a,b,f,u,d in CAR2:
    y0=b
    own=[q for q in Y.get(b,[]) if not q.get('cy')];pairs={(q['st'][0],q['st'][-1]) for q in own};A,B=OFF.get(a,{}),OFF.get(b,{})
    seen={s for q in own for s in q['st'] if s not in (q.get('of') or {})};bad={s for s in A if A[s]!=B.get(s,0) and s in seen}
    if not d: bad|={s for t in Y[a] for s in t['st'] if s in B and B[s]!=A.get(s,0)}
    OFF[b]=B={**{k:v for k,v in A.items() if k not in bad},**B};n=sk=0
    prev=[q for q in Y.get(b,[]) if q.get('cy')]
    for t in list(Y[a]):
        if t.get('cy'): continue
        st=t['st'];c=copy.deepcopy(t)
        if b=='2014':
            if t.get('p')=='s' or 'Šeštokai' in st: continue  # ran only until 2013-09-30
            if {'Vilnius','Kaunas'}<=set(st): continue  # already carried above
            for r in c['tr']:
                m=[(q,x) for q in own+prev for x in q['tr'] if same(st,r,q,x)]
                k=[s for i,s in enumerate(st) if i<len(r[2]) and r[2][i]];dp=[s for q,x in m for s in q['st']]
                if len(m)==1 and len(k)>len(dp) and not{'Vilnius','Kaunas'}<=set(k): w=copy.deepcopy(c);w['tr']=[copy.deepcopy(r)];w['cy']=[f,u];w['dp']=dp;DP14.append(w);print('dp14',r[0])
        if any(s in bad and not(a=='1991' and s in (t.get('of') or {})) for s in st) or (b=='1979' and st[0] in FOR and st[-1] in FOR and (st[0],st[-1]) in pairs) or ((st[0] in B or st[-1] in B) and (st[0],st[-1]) in pairs): sk+=len(t['tr']);continue
        # the year's own short book leaves out Panevėžys: keep the detailed row, only for journeys the short one cannot answer
        if ('Panevėžys' in st or b=='1975') and int(b)<1990:
            for r in c['tr']:
                if b!='1975' and not mid(r,st,'Panevėžys',0): continue
                m=[(q,x) for q in own+prev for x in q['tr'] if same(st,r,q,x)]
                if b=='1975' and m and st[0]!='Šiauliai' and st[0]!='Daugpilis':
                    dp={s for q,x in m for i,s in enumerate(q['st']) if i<len(x[2]) and x[2][i]};w=copy.deepcopy(c);w['tr']=[copy.deepcopy(r)];w['cy']=[f,u];w['dp']=sorted(dp);DPX.append((b,w));print('dp75',r[0]);continue
                if not m or any('Panevėžys' in q['st'] and mid(x,q['st'],'Panevėžys',0) for q,x in m): continue
                dp={s for q,x in m for i,s in enumerate(q['st']) if i<len(x[2]) and x[2][i]}
                k=[s for s in('Radviliškis','Šiauliai') if s in dp and mid(r,st,s,0)]
                df=[min((e:=abs(mid(r,st,s,0)-mid(x,q['st'],s,0))),1440-e) for q,x in m for s in k if mid(x,q['st'],s,0)]
                if not df or max(df)>75: print('dp no',b,r[0],df);continue
                w=copy.deepcopy(c);w['tr']=[copy.deepcopy(r)];w['cy']=[f,u];w['dp']=sorted(dp);DPX.append((b,w));print('dp',b,r[0],df)
        c['tr']=[r for r in c['tr'] if not any(same(st,r,q,x) for q in own+prev for x in q['tr'])]
        if not c['tr']: continue
        for r in c['tr']: r[2]=[x if s in B and B[s]==-60 and d else sh(x,d) for s,x in zip(st,r[2])]
        c['cy']=[f,u];n+=len(c['tr']);Y.setdefault(b,[]).append(c)
    print('carry2',a,b,n,'skipped',sk,'bad',bad)
for b,w in DPX+[('2014',w) for w in DP14]: Y[b].append(w)
print('no split',[(y,n) for y in SPL for n in SPL[y] if (y,n) not in DONE])
J={y:Y[y] for y in sorted(Y)}
J['1935']=[t for t in J['1935'] if '1935-05' not in t['s']]
J['1940']=[t for t in J['1940'] if 'periodika' not in t['s']]
J['1941']=[t for t in J['1941'] if 'Vārds' not in t['s']]
J['1962']=[t for t in J['1962'] if '1959' not in t['s']]
json.dump({'Y':J,'O':OFF},open('data.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('data.json'));S={}
for y in J:
    print(y,len(J[y]),sum(len(t['tr']) for t in J[y]))
    for t in J[y]:
        for s in t['st']: S.setdefault(s,set()).add(y)
print(sorted(S))
print([t['s'] for y in J for t in J[y]][0:3])

from collections import Counter as _C
print('CUTS',len(NS),_C((y,s) for y,n,s in NS))
