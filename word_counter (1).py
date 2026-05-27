#function

def wrd_cnt(text):
    #get rid of !
    punct=str.maketrans("!", " ")
    text=text.translate(punct)
    #get rid of ,
    punct=str.maketrans(",", " ")
    text=text.translate(punct)
    #turn string into list
    wrd_list=text.split()
    print(wrd_list)
    #word length
    print(len(wrd_list))

#main
wrd_cnt("what , is this !!!!")
