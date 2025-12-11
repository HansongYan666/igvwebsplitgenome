import sys,os

def split_fasta(infasta, outdir):
    dic = {}
    name = "name"
    seq = "seq"
    namelist = []
    for i in open(infasta):
        if i.startswith(">"):
            dic[name] = seq
            name = i.strip(">").split()[0]
            namelist.append(name)
            seq = ""
        else:
            seq += i
        
    dic[name] = seq
    
    for name in namelist:
        out = open(f"{outdir}/{name}.fasta", "w")
        out.write(f">{name}\n")
        out.write(dic[name])
        out.close()
        cmd = f"samtools faidx {outdir}/{name}.fasta"
        os.system(cmd)

    
            

if __name__ == "__main__":
    infasta = sys.argv[1]
    outdir = sys.argv[2]
    split_fasta(infasta, outdir)
    
            
            