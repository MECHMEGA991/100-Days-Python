# PyPi --> Already built packages

from prettytable import PrettyTable
table = PrettyTable()


table.add_column("Pokemon Name",["Pikachu","Squiritle","Charizad"])
table.add_column("Type",["Electric","Water","Fire"])

# table.align["Pokemon Name"] = "l"
table.align='l'
print(table)
