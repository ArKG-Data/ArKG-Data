import pandas as pd
import os

class Process:
    
    def __init__(self, unknownLabCode, testFlag):
        self.testing = testFlag
        self.sites = set()
        self.materials = set()
        self.materials_einfo = set()
        self.biomolecule = set()
        self.data = None
        self.unknownLabCode = unknownLabCode
        os.makedirs('output', exist_ok=True)


    def readExcel(self, fileName):
        self.data = pd.read_excel(fileName)

    def prefixes(self, file):
        file.write('@prefix : <https://arkg.cl/> . \n')
        file.write('@prefix wd: <http://www.wikidata.org/entity/> .\n')
        file.write('@prefix wdt: <http://www.wikidata.org/prop/direct/> .\n')
        file.write('@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n\n')

    def writeDatingsTTL(self, fileName):

        rows = len(self.data)
        data = self.data.to_dict()

        with open('output/' + fileName + ".ttl", 'w') as f:
            if self.testing:
                self.prefixes(f)

            for i in range(rows):
                radiocarbon = False
                # Laboratory Code
                if pd.isna(data["Laboratory Code"][i]) or str(data["Laboratory Code"][i]).lower() == 'no data':
                    labCode = "Unknown_Lab_Code_" + str(self.unknownLabCode)
                    self.unknownLabCode += 1
                else:
                    labCode = str(data["Laboratory Code"][i]).strip().replace(" ", "").replace("#", "").replace("&", "").replace(";", "").replace(":", "").replace(".", "").replace(",", "")
                    labCode = labCode.replace("-", "_")
                    labCode = labCode.replace("/", "_")

                f.write(
                        f':{labCode} a :Fechado .\n')
                
                if not pd.isna(data["Laboratory Code"][i]):
                    f.write(
                            f':{labCode} rdfs:label "{data["Laboratory Code"][i]}" .\n')
                else:
                    f.write(
                            f':{labCode} rdfs:label "no data" .\n')
                # Type of dating
                # ver aqui el bool de radiocarbon o tl?
                f.write(
                        f':{labCode} :dating_method "{data["Type of dating"][i]}" .\n')
                
                # RADIOCARBON
                # Radiocarbon Age BP and error

                if not pd.isna(data["Radiocarbon age BP"][i]):
                    radiocarbon = True
                    if isinstance(data["Radiocarbon age BP"][i], str):
                        age = data["Radiocarbon age BP"][i][1:]
                        einfo = data["Radiocarbon age BP"][0]
                        f.write(
                            f':{labCode} :14C_age {int(age)} .\n')
                        f.write(
                            f':{labCode} :age_einfo "Greater than" .\n')
                    else:
                        f.write(
                            f':{labCode} :14C_age {int(data["Radiocarbon age BP"][i])} .\n')
                    
                if not pd.isna(data["Radiocarbon age BP error"][i]):
                    f.write(
                        f':{labCode} :sd {int(data["Radiocarbon age BP error"][i])} .\n')
                    
                # THERMOLUMINESCENCE

                if not pd.isna(data["Reference year"][i]):
                    f.write(
                        f':{labCode} :TL_reference_year {int(data["Reference year"][i])} .\n')
                    
                if not radiocarbon:
                    f.write(
                        f':{labCode} :TL_age {int(data["TL age BP"][i])} .\n')
                    
                if not pd.isna(data["TL age BP error"][i]):
                    f.write(
                        f':{labCode} :sd {int(data["TL age BP error"][i])} .\n')
                    
                if not pd.isna(data["TL BC/AD date"][i]):
                    f.write(
                        f':{labCode} :TL_age_AC_DC {int(data["TL BC/AD date"][i])} .\n')
                

                # Material (Sample type)
                if not pd.isna(data["Sample type"][i]):
                    
                    if "/" in data["Sample type"][i]:
                        multiple = data["Sample type"][i].split("/")
                        for m in multiple:
                            self.materials.add(m.strip().capitalize())
                            material = m.strip().replace(" ", "_").replace("(","").replace(")","")
                            material = material.capitalize()
                            f.write(
                                f':{labCode} wdt:P186 :{material} .\n')
                    else:
                        self.materials.add(data["Sample type"][i].strip().capitalize())
                        material = data["Sample type"][i].strip().replace(" ", "_").replace("(","").replace(")","")
                        material = material.capitalize()
                        f.write(
                                f':{labCode} wdt:P186 :{material} .\n')
                
                # Extra info about material (Sample type info)

                if not pd.isna(data["Sample type info"][i]):
                    self.materials_einfo.add(data["Sample type info"][i].strip().capitalize())
                    f.write(
                            f':{labCode} :sample_type_info :{data["Sample type info"][i].strip().replace("/", "%2F").replace(".", "").replace("?", "").replace(" ", "_").replace("(", "%28").replace(")", "%29").replace(" ", "").replace("&", "%26").replace(",", "%2C").capitalize()} .\n')
                
                # Biomolecule

                if not pd.isna(data["Biomolecule"][i]):
                    self.biomolecule.add(data["Biomolecule"][i].strip().capitalize())
                    f.write(
                            f':{labCode} :biomolecule :{data["Biomolecule"][i]} .\n')


                # delta13c

                if not pd.isna(data["d13C"][i]):
                    f.write(
                            f':{labCode} :delta13C {data["d13C"][i]} .\n')
                    
                # Unit

                if not pd.isna(data["Unit"][i]):
                    f.write(
                            f':{labCode} :unit "{data["Unit"][i]}" .\n')

                # Level

                if not pd.isna(data["Level"][i]):
                    f.write(
                            f':{labCode} :level "{data["Level"][i]}" .\n')

                # Archaeological Site

                self.sites.add(data["Site"][i])
                f.write(
                        f':{labCode} wdt:P9047 :{data["Site"][i].replace(" ", "").replace("*", "").replace(" ", "-").replace("/", "%2F").replace(",", "%2C").replace('"', '%27').replace("(", "%28").replace(")", "%29").replace("&", "%26").replace(";", "%3B").replace(".", "").replace("‚", "").replace("#", "%23")} .\n')


                # Publications
                if not pd.isna(data["Publications"][i]):
                    f.write(
                            f':{labCode} wdt:P1343 "{data["Publications"][i].strip()}" .\n')
                
                # Data compilation 
                if not pd.isna(data["Data compilation"][i]):
                    f.write(
                            f':{labCode} :data_compilation "{data["Data compilation"][i].strip().replace('"', "'")}" .\n')

                f.write('\n\n')
        
    def writeSitesTTL(self, fileName):
        with open('output/' + fileName + "-sites.ttl", 'w') as f:
            if self.testing:
                self.prefixes(f)

            for site in self.sites:
                f.write(
                f':{site.replace(" ", "").replace("*", "").replace(" ", "-").replace("/", "%2F").replace(",", "%2C").replace('"', '%27').replace("(", "%28").replace(")", "%29").replace("&", "%26").replace(";", "%3B").replace(".", "").replace("‚", "").replace("#", "%23")} a :ArchSite .\n')
        
            f.write('\n\n')

            for site in self.sites:
                f.write(
                f':{site.replace(" ", "").replace("*", "").replace(" ", "-").replace("/", "%2F").replace(",", "%2C").replace('"', '%27').replace("(", "%28").replace(")", "%29").replace("&", "%26").replace(";", "%3B").replace(".", "").replace("‚", "").replace("#", "%23")} rdfs:label "{site.strip().replace('"', "'")}" .\n')

    def writeLabelsTTL(self):
        with open('output/labels.ttl', 'w') as f:
            if self.testing:
                self.prefixes(f)

            for material in self.materials:
                f.write(f':{material.strip().replace(" ", "_").replace("(","").replace(")","").capitalize()} rdfs:label "{material.strip().capitalize()}" .\n')

            f.write('\n\n')

            for einfo in self.materials_einfo:
                f.write(f':{einfo.strip().replace("/", "%2F").replace(".", "").replace("?", "").replace(" ", "_").replace("(", "%28").replace(")", "%29").replace(" ", "").replace("&", "%26").replace(",", "%2C").capitalize()} rdfs:label "{einfo.strip().capitalize()}" .\n')

            f.write('\n\n')

            for bio in self.biomolecule:
                f.write(f':{bio} rdfs:label "{bio.strip().capitalize()}" .\n')