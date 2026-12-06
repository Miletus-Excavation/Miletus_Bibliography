import csv
import io
import os

zotero_csv = "./out/data/Milet_Bibliography_CSV.csv"
result_file = "./out/html/milet-bibliography-html-tablerows"

print("Converting file: ", zotero_csv)

# Import and sort the bibliohraphy data as a dictionary
with io.open(str(zotero_csv), encoding="utf-8") as impfile:
	dict_list = []
	reader = csv.DictReader(impfile, delimiter=',')
	for row in reader:
		dict_list.append(row)

dict_list = sorted(dict_list, key=lambda k: (k['Publication Year'], k['Author']), reverse=True)

# Prepare and write the new file. It is supposed to be a text-file that 
# contains an HTML table, with the columns:
# 	<table class="db_table">
# 	<thead>
# 	<tr>
# 		<th>Titel</th>
# 		<th data-label="true">Autor</th>
# 		<th data-label="true">Jahr</th>
# 		<th data-label="true">Zeitschrift / Reihe</th>
# 		<th>Literaturangabe</th>
# 		<th data-label="true">Tags</th>
# 		<th>Abstract</th></tr>
# 	</thead>
# 	<tbody>
# 	... [data goes here]
# 	</table>
# that can be copied into the CMS at UHH to provide the bibliography as a 
# sortable table directly on the Miletus Excavation homepage. 
# see: https://www.miletgrabung.uni-hamburg.de/material/bibliographie/bibliographie-tabelle.html
# For that, all data needs to be put into the corresponding cells, which is done
# by iterating over the dict and filling 
os.makedirs(os.path.dirname(result_file), exist_ok=True)
with io.open(str(result_file+".txt"), "w", encoding="utf-8") as file:
	for i in range(len(dict_list)):
		if str(dict_list[i]['Author']) == "Author":
			# Funny: The csv headings appear multiple times in the files
			# because that is how i get them from the API.abs
			# This is a workaround. ;)
			continue
		file.write("<tr>\n")
		
		# <th>Titel</th>
		file.write("<td>"+str(dict_list[i]['Title'])+"</td>\n")
		
		# <th data-label="true">Autor</th>
		if str(dict_list[i]['Author']) == "":
			file.write("<td>"+str(dict_list[i]['Editor'])+"</td>\n")
		else: 
			file.write("<td>"+str(dict_list[i]['Author'])+"</td>\n")
		
		# <th data-label="true">Jahr</th>
		file.write("<td>"+str(dict_list[i]['Publication Year'])+"</td>\n")

		# <th data-label="true">Zeitschrift / Reihe</th>
		file.write("<td>")
		if str(dict_list[i]['Item Type']) == "journalArticle":
			file.write(str(dict_list[i]['Publication Title']))
		elif str(dict_list[i]['Series']) != "":
			file.write(str(dict_list[i]['Series']))
		file.write("</td>\n")

		# <th>Literaturangabe</th>
		file.write("<td>\n")
		if str(dict_list[i]['Item Type']) == "book":
			if str(dict_list[i]['Author']) == "":
				file.write(str(dict_list[i]['Editor']))
			else:
				file.write(str(dict_list[i]['Author']))
			file.write(", ")
			file.write(str(dict_list[i]['Title']))
			file.write(" ("+str(dict_list[i]['Place'])+" "+str(dict_list[i]['Publication Year'])+")")
		elif str(dict_list[i]['Item Type']) == "bookSection":
			file.write(str(dict_list[i]['Author']))
			file.write(", ")
			file.write(str(dict_list[i]['Title']))
			file.write(", in: ")
			file.write(str(dict_list[i]['Editor']))
			file.write(", ")
			file.write(str(dict_list[i]['Publication Title']))
			file.write(" ("+str(dict_list[i]['Place'])+" "+str(dict_list[i]['Publication Year'])+")")
			file.write(", "+str(dict_list[i]['Pages']))
		elif str(dict_list[i]['Item Type']) == "journalArticle":
			file.write(str(dict_list[i]['Author']))
			file.write(", ")
			file.write(str(dict_list[i]['Title']))
			file.write(", ")
			file.write(str(dict_list[i]['Publication Title'])+" "+str(dict_list[i]['Volume']))
			file.write(", ")
			file.write(str(dict_list[i]['Publication Year']))
			file.write(", ")
			file.write(str(dict_list[i]['Pages']))
		elif str(dict_list[i]['Item Type']) == "thesis":
			file.write(str(dict_list[i]['Author']))
			file.write(", ")
			file.write(str(dict_list[i]['Title']))
			file.write(" (")
			file.write(str(dict_list[i]['Type'])+" "+str(dict_list[i]['Publisher'])+" "+str(dict_list[i]['Publication Year']))
			file.write(")")
		elif str(dict_list[i]['Item Type']) == "dictionaryEntry":
			file.write(str(dict_list[i]['Publication Title'])+" "+str(dict_list[i]['Volume']))
			file.write(" ("+str(dict_list[i]['Publication Year'])+") "+str(dict_list[i]['Pages']))
			file.write(" s.v. "+str(dict_list[i]['Title']))
			file.write(" ("+str(dict_list[i]['Author'])+")")
		file.write("")
		if str(dict_list[i]['DOI']) != "":
			file.write(" <br> <a href=\"https://doi.org/"+str(dict_list[i]['DOI'])+"\">Online verfügbar (DOI)</a>")
		elif str(dict_list[i]['Url']) != "":
			file.write(" <br> <a href=\""+str(dict_list[i]['Url'])+"\">Online verfügbar (Link)</a>")
		file.write("</td>\n")
		# TODO
		# It is a bit insane to build the citation like this. It would
		# be much better to fill this whole table when I also had bibtex
		# to give me proper citations. However, I am lazy and this already
		# exists.
		# file.write("<td>"+str(dict_list[i]['Publication Title']))
		# if str(dict_list[i]['Volume']) != "":
		# 	file.write(" "+str(dict_list[i]['Volume']))
		# if str(dict_list[i]['Pages']) != "":
		#	file.write(", Seiten "+str(dict_list[i]['Pages']))
	 	# if str(dict_list[i]['Editor']) != "":
		# file.write(" (Hrsg.: "+str(dict_list[i]['Editor'])+") ")
		file.write("</td>\n")
		
		# <th data-label="true">Tags</th>
		file.write("<td>"+str(dict_list[i]['Manual Tags'])+"</td>\n")
		
		# <th>Abstract</th></tr>
		file.write("<td>"+str(dict_list[i]['Abstract Note'])+"</td>\n")

		file.write("</tr>\n\n")

print("Done. Saved as "+str(result_file)+".txt")
