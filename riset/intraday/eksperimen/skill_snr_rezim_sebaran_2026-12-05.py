import sys, os, importlib.util, collections
REPO=sys.argv[1]; sys.path.insert(0, os.path.join(REPO,"riset","massal")); sys.path.insert(0, os.path.join(REPO,"riset")); sys.path.insert(0, REPO)
import intraday as B
sp=importlib.util.spec_from_file_location("u", os.path.join(REPO,"riset/intraday/massal/keluarga_usulan.py")); U=importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
M=B.Mesin(*B.muat(sys.argv[2])); tr=U._trade_lengkap(M)
for jenis,sn,pad in (("hari",0,0.0),("minggu",0,0.0),("swing",3,0.0)):
    C=collections.Counter(); R=collections.defaultdict(float)
    for o in tr:
        z=U._rezim_snr(M,o,jenis,sn,pad); key=(o["m"],o["d"],"searah" if z==o["d"] else ("lawan" if z==-o["d"] else "dalam")); C[key]+=1; R[key]+=o["R"]
    print(jenis, {k:(C[k], round(R[k]/C[k],3)) for k in sorted(C)})
