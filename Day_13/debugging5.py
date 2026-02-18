# Using print debugging

# word_per_page=0
#
# pages=int(input("Number of pages"))
# word_per_page==int(input("Number of word per page")) # Error in this line
#
# total_words=pages*word_per_page
#
# print(total_words)


word_per_page=0

pages=int(input("Number of pages"))
word_per_page==int(input("Number of word per page")) # Error in this line

total_words=pages*word_per_page

print(f"pages={pages}")
print(F"word_per_page={word_per_page}") # single = sign used
print(total_words)