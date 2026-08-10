# Functions with Outputs
def format_name(f_name, l_name):
    first_name_lowercase = f_name.lower()
    # new_f_name = first_name_lowercase.title()
    f_name_first_letter_lower = f_name[0]
    f_name_first_letter_upper = f_name[0].upper()
    new_f_name = first_name_lowercase.replace(f_name_first_letter_lower, f_name_first_letter_upper, 1)

    last_name_lowercase = l_name.lower()
    # new_l_name = last_name_lowercase.title()
    l_name_first_letter_lower = l_name[0]
    l_name_first_letter_upper = l_name[0].upper()
    new_l_name = last_name_lowercase.replace(l_name_first_letter_lower, l_name_first_letter_upper, 1)

    return new_f_name, new_l_name


first_name = "blITz"
last_name = "drEAmrider"
print(format_name(first_name, last_name))


