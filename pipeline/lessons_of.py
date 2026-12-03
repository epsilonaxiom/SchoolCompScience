import ast, sys
s = open("/mnt/project-files/cs-channel/pipeline/combine.py").read(); a = s.index("\nGROUPS = {") + 10
print(" ".join(ast.literal_eval(s[a:s.index("\nif __name__")].strip())[sys.argv[1]]))
