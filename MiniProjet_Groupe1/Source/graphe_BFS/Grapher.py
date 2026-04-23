def generate_dot_file(tree_data, output_filename):
    def calculate_depth(node_id):
        """Calcule la profondeur d'un nœud en suivant les relations parent-enfant."""
        depth = 0
        current = node_id
        while current is not None and current in tree_data:
            # Décompacter les 3 premiers éléments (état, transition, parent_id)
            state, transition, parent_id = tree_data[current]
            current = parent_id
            if current is not None:
                depth += 1
        return depth

    with open(output_filename, "w") as f:
        f.write("digraph PuzzleTree {\n")
        f.write('  node [shape=plaintext];\n')
        
        for key, data in tree_data.items():
            state, transition, parent_id = data
            
            state_with_zeros = [[0 if val is None else val for val in row] for row in state]
            
            # Calculer la profondeur
            depth = calculate_depth(key)
            
            # Créer une table pour représenter le nœud
            table_rows = "".join(
                f'<tr>{"".join(f"<td>{val}</td>" for val in row)}</tr>'
                for row in state_with_zeros
            )
            f.write(
                f'''  {key} [label=<
                    <table border="1" cellborder="1" cellspacing="0">
                        <tr><td colspan="5">Depth={depth}</td></tr>
                        {table_rows}
                    </table>
                >];
                '''
            )
        
        # Création des arêtes entre les nœuds (parent -> enfant), sans l'attribut move
        for child_id, data in tree_data.items():
            _, _, parent_id = data
            if parent_id is not None:
                f.write(f'  {parent_id} -> {child_id};\n')
        
        f.write("}\n")
    print(f"Fichier .dot généré : {output_filename}")


def read_tree_from_file(file_path):
    tree_data = {}
    with open(file_path, 'r') as f:
        lines = f.readlines()
        for line in lines:
            parts = line.split(':--')
            if len(parts) < 2:
                continue
            state_info = parts[1].strip()
            state, transition, parent_id = eval(state_info)  
            
            state_key = int(parts[0].strip())  # ID du nœud
            # Modifier cette ligne pour gérer correctement None
            parent_id = int(parent_id) if parent_id is not None else None  # ID du parent ou None
            
            # Ajouter l'état au dictionnaire
            tree_data[state_key] = (state, transition, parent_id)

    return tree_data


# Exemple d'utilisation
input_file = "graphe_BFS\puzzle_graph.txt"  
output_file = "graphe_BFS\puzzle_tree_BFS.dot"  # Nom du fichier .dot de sortie


tree_data = read_tree_from_file(input_file)

# Générer le fichier .dot
generate_dot_file(tree_data, output_file)
