import string
STOPWORDS={"the", "and", "is", "in", "to", "of", "for", "on", "with", "as", "by",
           "an", "at", "from", "or", "that", "this", "be", "are", "was", "were",
           "it", "its", "has", "have", "had", "will", "would", "can", "could",
           "should", "a"}
def read_file(filename):
    with open(filename,'r',encoding='utf-8') as file:
        return file.read()
def preprocess(text):
    text=text.lower()
    text=text.translate(str.maketrans("","",string.punctuation))
    words=text.split()
    filtered_words=[word for word in words if word not in STOPWORDS]
    return filtered_words
def calculate_match(resume_words, jd_words):
    resume_set=set(resume_words)
    jd_set=set(jd_words)

    matching_keywords=resume_set.intersection(jd_set)

    if len(jd_set)==0:
        matching_percentage=0
    else:
        matching_percentage=(len(matching_keywords)/len(jd_set))*100
    return matching_keywords, matching_percentage
def main():
    resume_text=read_file("resume.txt")
    jd_text=read_file("jd.txt")

    resume_words=preprocess(resume_text)
    jd_words=preprocess(jd_text)

    matching_keywords, matching_percentage=calculate_match(resume_words, jd_words)

    print("Matching Keywords:")
    print(matching_keywords)
    print("Matching percentage=",round(matching_percentage,2),'%')
if __name__=="__main__":
    main()