from guild_actions import *

# TEST 2
print("TEST 2 BEGIN")

print("get wealthy adventurers")
print(get_wealthy_adventurers(130))

print("get eligible quests")
print(get_eligible_quests()[:10])

print("Get class summary")
print(get_class_summary())

recruit_member("TestHero2", "Mage", 12, 122)
update_member_level(1, 100)
banish_member(5)