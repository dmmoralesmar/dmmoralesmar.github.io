import re
import os

# Tu lista de publicaciones (puedes añadir más aquí siguiendo el mismo formato)
raw_data = """
Ramírez-Chaves H. E., Morales-Martínez D. M., Cardona-Giraldo A., Castellanos O., Ospina O., Ossa-López P. A., Rivera-Páez F. A., Noguera-Urbano E. A. 2025. Systematics of the dwarf red brocket, Mazama rufina (Pucheran, 1851) (Mammalia: Artiodactyla: Cervidae), with the description of a new genus. Zootaxa. 5711 (2): 223-240. https://doi.org/10.11646/zootaxa.5711.2.4
Ramírez-Chaves, H. E., Pestalozzi, M., Henao-Osorio, J. J., Muñoz Quintero, A., Morales-Martínez, D. M. 2025. Confirming the presence of the Bare-tailed woolly opossum, Caluromys philander (Didelphidae) in Colombia. Mammalia. https://doi.org/10.1515/mammalia-2025-0070
Marín-Puerta S., Morales-Martínez D. M., Pulido Santacruz P., Ramírez-Chaves H. E. 2025. Leopardus narinensis Ruiz-García, Pinedo-Castro & Shostell, 2023 (Mammalia, Carnivora, Felidae) is a junior synonym of Leopardus pardinoides (Gray, 1867): the need for good practices in nomenclatural and taxonomic proposals. Zoosystematics and Evolution 101(3): 1297-1307. https://doi.org/10.3897/zse.101.152765
López-Rivera C., Robayo-Sánchez L. N., Ramírez-Hernández A., Cuéllar-Sáenz J. A., Villar J. D., Córtes-Vecino J. A., Rivera-Páez F. A., Ossa-López P. A., Ospina-Pérez E. M., Henao-Osorio J. J., Cardona-Giraldo A., Racero-Casarrubia J., Rodríguez-Posada M. E., Morales-Martinez D. M., Hidalgo M., Ramírez-Chaves H. E. 2024. Diversity of ectoparasitic bat flies (Diptera, Hippoboscoidea) in inter-Andean valleys: evaluating interactions in the largest inter-Andean basin of Colombia. ZooKeys 1221: 377-400. https://doi.org/10.3897/zookeys.1221.127890
Ramírez-Chaves H. E., Mazepa G. O., Morales-Martínez D. M., Suárez-Castro A. F., Colmenares-Pinzón J. E., Pulido-Santacruz P., Noguera-Urbano E. A. 2025. A review of the Quichua Porcupine Coendou quichua complex (Rodentia: Erethizontidae) with the description of a new species from Colombia. Journal of Mammalogy, ahead of print, 1-18. https://doi.org/10.1093/jmammal/gyae140
López-Rivera C, Robayo-Sánchez L. N., Ramírez-Hernández A., Cuéllar-Saénz J. A., Villar J. D., Cortés-Vecino J. A., Rivera-Páez F. A., Ossa-López P. A., Ospina-Pérez E. M., Henao-Osorio J. J., Cardona-Giraldo A., Racero-Casarrubia J., Rodríguez-Posada M. E., Morales-Martinez D. M., Hidalgo M, Ramírez-Chaves H. E. 2024. Diversity of ectoparasitic bat flies (Diptera, Hippoboscoidea) in inter-Andean valleys: evaluating interactions in the largest inter-Andean basin of Colombia. ZooKeys 1221: 377–400. https://doi.org/10.3897/zookeys.1221.127890
Ramírez-Chave, H. E., Roncancio-Duque N., Morales-Martíne, D. M. 2024. Los hipopótamos introducidos en Colombia: una oportunidad para los estudios biológicos y la educación ambiental. Revista De La Academia Colombiana De Ciencias Exactas, Físicas Y Naturales. 48(187): 404-406. https://doi.org/10.18257/raccefyn.2643
Ramírez-Chaves H. E., Roncancio-Duque N., Morales-Martínez D. M. 2023. Beyond hippos: Evidence of an introduced deer in Colombia. Revista de la Academia Colombiana de Ciencias Exactas, Físicas y Naturales. 47(185): 882–888. https://doi.org/10.18257/ raccefyn.1953
Martínez-Medina D., Calderón-Acevedo C. A., Morales-Martínez D. M., Ramírez-Chaves H. E., Rodríguez-Posada M. E. 2023. Descripción de las señales de ecolocalización de Histiotus colombiae (Chiroptera: Vespertilionidae) en Cundinamarca, Colombia. Mammalogy Notes 9(2): 392. https://doi.org/10.47603/mano.v9n2.392
Calderón-Acevedo C. A., Morales-Martínez D. M., Martínez-Medina D., Rodríguez-Posada M. E. 2023. Distribution and range extension of Anoura cadenai Mantilla-Meluk & Baker 2006 in the central and eastern Colombian Andes, and comments on the distribution of A. fistulata Muchhala, Mena-Valenzuela & Albuja 2005 in Colombia. Check List 19 (5): 757-765. https://doi.org/10.15560/19.5.757
Ramírez-Chaves H. E., Morales-Martínez D. M., Martínez-Medina D., Ossa-López P. A., Rivera-Páez F. A. 2023. Revising the diversity within the Dwarf Dog-faced Bat, Molossops temminckii (Chiroptera, Molossidae), with the revalidation of the endangered Molossops griseiventer. ZooKeys 1180: 237–256. https://doi.org/10.3897/zookeys.1180.109091
Ramírez-Chaves H. E., Cardona-Giraldo A. Ossa-López P. A., Arias Monsalve H. F., Rivera-Páez F. A., Morales-Martínez D. M. 2023 Confirming the presence of Lasiurus frantzii (Peters, 1870) (Chiroptera, Vespertilionidae) in South America: more questions than answers. ZooKeys 1180: 145-157. https://doi.org/10.3897/zookeys.1180.105497
Ramírez-Chaves H. E., Alarcón M., Noguera-Urbano E. A., Pérez W., Torres-Martínez M., Ossa-López P. A, Rivera-Páez F. A, Morales-Martínez D. M. 2023. Systematics, morphometrics, and distribution of Eptesicus fuscus miradorensis, with notes on baculum morphology and natural history. Therya, 14(2):299-311. http://doi.org/10.12933/therya-23-2290
Morales-Martínez D. M., Suárez-Castro A. F., López Arévalo H. F. 2022. Diversity of bats of Sierra de la Macarena with comments on their ecological patterns. Mastozoología Neotropical, 29(2):e0786. http://doi.org/10.31687/saremMN.22.29.2.11.e0786
Morales-Martínez D. M. 2022. Murciélagos (Chiroptera) de dos localidades de la cuenca alta y media del río Apaporis, Guaviare y Vaupés, Colombia. Revista Colombia Amazónica, 13:93-99.
Morales-Martínez D. M., Atuesta-Dimian N., Martínez-Medina D., Gutiérrez-Sanabria D. R., Rodríguez-Posada M. E. 2021. Completeness of rapid assessments of medium and large mammal diversity in the northwestern Amazon in Colombia. Acta Amazonica 51(3): 224-233. http://dx.doi.org/10.1590/1809-4392202100741
Ramírez-Chaves H. E., Morales-Martínez D. M., Pérez W. A., Velásquez-Guarín D., Mejía-Fontecha I. Y., Ortiz-Giraldo M., Ossa-López P. A., Rivera Páez F. A. 2021. A new species of small Eptesicus Rafinesque (Chiroptera: Vespertilionidae) from northern South America. Zootaxa (3): 489-520. https://doi.org/10.11646/zootaxa.5020.3.4
Rodríguez-Posada M. E., Morales-Martínez D. M., Ramírez-Chaves H. E., Martínez-Medina D., Calderón-Acevedo, C. A. 2021. A new species of Long-eared Brown Bat of the genus Histiotus (Chiroptera) and the revalidation of Histiotus colombiae. Caldasia, 43(2): 221-234. https://doi.org/10.15446/caldasia.v43n2.85424
López-Arévalo H. F., Morales-Martínez D. M., Mora-Beltrán C., Calderón-Capote M. C., Cárdenas-González C., Atuesta-Dimian N., Melo M.J., Ramírez W. 2021. Mamíferos (Mammalia) de San José del Guaviare, Colombia. Biota Colombiana, 22(2): 127-146. https://doi.org/10.21068/c2021.v22n02a07
Morales-Martínez D. M. 2021. Mamíferos (Mammalia) de la Amazonía colombiana. Revista de la Academia de Ciencias Exactas Físicas y Naturales, 45(175): 474-488. https://doi.org/10.18257/raccefyn.1318
Martínez-Medina D., Calderón-Acevedo, C. A., Morales-Martínez D. M., Rodríguez-Posada M. E. 2021. Evaluation of the potential highest altitudinal record of Micronycteris hirsuta. Therya Notes, 2: 56–64. https://doi.org/10.12933/therya_notes-21-36
Morales-Martínez D. M., López-Arévalo H. F., Vargas-Ramírez M. 2021. Beginning the quest: phylogenetic hypothesis and identification of evolutionary lineages in bats of the genus Micronycteris (Chiroptera, Phyllostomidae). ZooKeys, 1028: 135–159. https://doi.org/10.3897/zookeys.1028.60955
Morales-Martínez D. M., Rodríguez-Posada M. E., Ramírez-Chaves H. E. 2021. A new cryptic species of yellow-eared bat Vampyressa melissa species complex (Chiroptera: Phyllostomidae) from Colombia. Journal of Mammalogy, 102(1): 90–100. https://doi.org/10.1093/jmammal/gyaa137
Morales-Martínez D. M., Rodríguez-Posada M. E., Acosta-Morales S. G., Saldarriaga A. M. 2021. First confirmed record of the LaVal’s Disk-winged Bat, Thyroptera lavali Pine, 1993 (Chiroptera, Thyropteridae), from Colombia. Check List, 17(2): 471–478. https://doi.org/10.15560/17.2.471
Chacón-Pacheco J., Avendaño Maldonado L., Agamez-López C., Mejía-Fontecha I., Velásquez-Guarín D., Ossa-López P., Rivera-Páez F., Morales-Martínez D. M., Ramírez-Chaves, H. 2021. Distribution of the dwarf dog-faced bat Molossops temminckii (Chiroptera: Molossidae) in Colombia and comments on its morphometry. Mammalia, 85(2): 182–188. https://doi.org/10.1515/mammalia-2020-0051
Ramírez-Chaves H. E., Carantón-Ayala D., Morales-Martínez D. M., Rosero E. 2020. Filling distribution gaps: first record of the Western Amazonian Dwarf Porcupine, Coendou ichillus Voss & Da Silva, 2001 (Mammalia, Rodentia), in the Napo Moist Forests ecoregion of Colombia. Check List, 16(6): 1627–1631. https://doi.org/10.15560/16.6.1627
Morales-Martínez D. M., Díaz D. 2020. Evaluación rápida de la diversidad de murciélagos (Mammalia: Chiroptera) en un gradiente altitudinal andino-amazónico en el Parque Andakí (Caquetá, Colombia). Revista Colombia Amazónica, 12: 95–108.
Atuesta-Dimian N., García-Villalba J., Morales-Martínez D. M. 2020. Mamíferos medianos y grandes de la transición Andino-Amazónica del Parque Andakí, municipio de Belén los Andaquíes, Caquetá, Colombia. Revista Colombia Amazónica, 12: 111-123.
Morales-Martínez D. M., López-Arévalo H. F., Montenegro-Díaz O. L. 2020. Los ensamblajes de murciélagos de la Serranía de la Lindosa son diversos y heterogéneos. Acta Biológica Colombiana, 25(3): 322–332. https://doi.org/10.15446/abc.v25n3.78886
Ramírez-Chaves H. E., López-Ordóñez J. P., Aya-Cuero C. A., Velásquez-Guarín D., Cardona-Giraldo A., Atuesta-Dimian N., Morales-Martínez D. M., Rodriguez-Posada M.E. 2020 Filling distribution gaps: new records of the Brazilian Porcupine, Coendou prehensilis (Linnaeus, 1758) (Mammalia, Rodentia), in 10 departments of Colombia. Check List, 16(4): 927–932. https://doi.org/10.15560/16.4.927
Ramírez-Chaves H. E., Noguera-Urbano E. A., Morales-Martínez D. M., Zurc D., Vargas-Arboleda A. F., Mantilla- Meluk H. 2020. Endemic bats (Mammalia: Chiroptera) of Colombia: State of knowledge, distribution, and conservation. Universitas Scientiarum, 25(1): 55–94. https://doi.org/10.11144/Javeriana.SC25-1.ebm
Morales-Martínez D. M., Ramírez-Chaves H. E., Colmenares-Pinzón J. E., Gómez L. G. 2020. The Koepcke’s spear-nosed bat, Gardnerycteris koepckeae (Gardner and Patton, 1972) (Chiroptera: Phyllostomidae), is not endemic to Peru: first record from the Amazon foothills of Colombia. Mammalia, 84(5): 439–447. https://doi.org/10.1515/mammalia-2019-0107
Morales-Martínez D. M., Rodríguez-Posada M. E., Fernández-Rodríguez C., Calderón-Capote M. C., Gutiérrez-Sanabria D. R. 2018. Spatial variation of bat diversity between three floodplain-savanna ecosystems of the Colombian Llanos. Therya, 9: 41–52. https://doi.org/10.12933/therya-18-537
Morales-Martínez D. M., López-Arévalo H. F. 2018. Distribución y conservación de los murciélagos del género Lonchorhina (Chiroptera: Phyllostomidae) en Colombia. Caldasia, 40: 349–365. https://doi.org/10.15446/caldasia.v40n2.70415
Morales-Martínez D. M., Camacho M. A., Burneo S. F. 2018. Distribution and morphometric variation of Micronycteris schmidtorum (Sanborn, 1935) (Chiroptera: Phyllostomidae) in north South America with the first record from Ecuador. Mastozoología Neotropical, 25(2): 391–398.
Acevedo-Charry O., Henao-Rodríguez M.P., Morales-Martínez D. M. 2018. Incidental records of mammals from Leguízamo, Putumayo, Amazon region at the southern border of Colombia. Mammalogy notes, 4(2): 34–37. 
Rodríguez-Posada M. E., Morales-Martínez D. M., Gutiérrez-Sanabria D. R., Calderón-Capote M. C., Fernández-Rodríguez C. 2017. New records of the rare bat Vampyressa melissa Thomas, 1926 (Chiroptera: Phyllostomidae: Stenodermatinae) from the eastern slope of the Andes in the Colombian Orinoco basin. Mammalia, 82(3): 298–302. https://doi.org/10.1515/mammalia-2016-0172
Rodríguez-Posada M. E., Fernández-Rodríguez C., Morales-Martínez D. M., Calderón-Capote M. C. 2017. First record of the De Vivo’s Disk-winged Bat, Thyroptera devivoi Gregorin, Gonçalves, Lim & Engstrom, 2006 (Chiroptera, Thyropteridae), from Colombia, with comments about the record of Thyroptera lavali Pine, 1993 from the country. Checklist, 13: 355–361. https://doi.org/10.15560/13.4.355
Ramírez-Chaves H. E., Suárez-Castro A. F., Morales-Martínez D. M., Vallejo-Pareja M. C. 2016. Richness and distribution of porcupines (Erethizontidae: Coendou) from Colombia. Mammalia, 80(2): 181–191.  https://doi.org/10.1515/mammalia-2014-0158
Morales-Martínez D. M., Cárdenas-González C., Fernández-Rodríguez C., Rodríguez-Posada M. E., Moreno-Bejarano L. M. 2016. Nuevos registros de Natalus tumidirostris (Chiroptera: Natalidae) en Colombia, con notas sobre su variación morfométrica. Mastozoología Neotropical, 23: 557–565.
Calderón-Capote M. C., Morales-Martínez D. M., Fernández-Rodríguez C., Rodríguez-Posada M. E. 2016. First confirmed records of the rare Short-eared Bat, Cyttarops alecto Thomas, 1913 (Chiroptera: Emballonuridae), from the Orinoco Llanos of Colombia. Checklist, 12: 1–5. https://doi.org/10.15560/12.5.1980
Morales-Martínez D. M., Henao-Cárdenas M. M. 2015. Primer registro y extensión altitudinal de Choeroniscus godmani (Chiroptera: Phyllostomidae) para el casco urbano de Bogotá D.C., Colombia. Mammalogy notes, 2(1): 16–18.
Morales-Martínez D. M., Ramírez-Chaves H. E. 2015. The distribution of bats of genus Lasiurus (Vespertilionidae) in Colombia, with notes on taxonomy, morphology, and ecology. Caldasia, 37(2): 397–408. https://doi.org/10.15446/caldasia.v37n2.54392
Morales-Martinez D. M., Suarez-Castro A. F. 2014. New records for Glyphonycteris Thomas, 1896 (Chiroptera: Phyllostomidae) from Colombia. Checklist, 10(3): 639–644. https://doi.org/10.15560/10.3.639
Morales-Martinez D. M. 2013. Primer registro de Peropteryx pallidoptera (Chiroptera: Emballonuridae) en Ecosistemas de Sabana. Therya, 4(2): 401–407. https://doi.org/10.12933/therya-13-134

""" # He puesto un ejemplo, pero pega TODA tu lista aquí dentro.

# Carpeta de destino
output_dir = "src/content/publications"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Expresión regular para separar: Autores, Año, Título, Revista y DOI
pattern = r"^(.*?) (\d{4})\. (.*?\.) (.*?\.) (https?://.*)$"

for line in raw_data.strip().split('\n'):
    line = line.strip()
    if not line: continue
    
    match = re.match(pattern, line)
    if match:
        authors, year, title, journal, doi = match.groups()
        
        # Crear un nombre de archivo amigable (slug)
        clean_title = re.sub(r'[^\w\s-]', '', title.lower()[:30]).replace(' ', '-')
        filename = f"{year}-{clean_title}.md"
        
        content = f"""---
title: "{title.strip('.')}"
authors: "{authors}"
journal: "{journal.strip()}"
pubDate: {year}-01-01
doi: "{doi}"
---"""
        
        with open(os.path.join(output_dir, filename), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Creado: {filename}")