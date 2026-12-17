"""Mine frequent itemsets and association rules (Apriori-style) from transactions."""
from itertools import combinations
def support(transactions,itemset):
    s=set(itemset); return sum(1 for t in transactions if s<=set(t))/len(transactions)
def frequent_itemsets(transactions,min_sup=0.3,max_size=3):
    items=sorted(set(i for t in transactions for i in t)); out=[]
    for size in range(1,max_size+1):
        for combo in combinations(items,size):
            sup=support(transactions,combo)
            if sup>=min_sup: out.append((combo,sup))
    return out
def rules(transactions,min_sup=0.3,min_conf=0.6):
    out=[]
    for itemset,sup in frequent_itemsets(transactions,min_sup):
        if len(itemset)<2: continue
        for r in range(1,len(itemset)):
            for ante in combinations(itemset,r):
                cons=tuple(i for i in itemset if i not in ante)
                conf=sup/support(transactions,ante); lift=conf/support(transactions,cons)
                if conf>=min_conf: out.append((ante,cons,sup,conf,lift))
    return sorted(out,key=lambda x:-x[4])
def main():
    tx=[["milk","bread","butter"],["bread","butter"],["milk","bread"],["milk","eggs"],["bread","butter","eggs"],["milk","bread","butter","eggs"],["bread","jam"],["milk","bread","jam"],["butter","jam"],["milk","butter"]]
    print("Frequent itemsets:")
    for itemset,sup in frequent_itemsets(tx): print(" ",itemset,f"support={sup:.2f}")
    print("Rules (by lift):")
    for a,c,sup,conf,lift in rules(tx)[:8]:
        print(f"  {a} -> {c} support={sup:.2f} confidence={conf:.2f} lift={lift:.2f}")
if __name__=="__main__": main()
