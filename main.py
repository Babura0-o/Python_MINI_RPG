# A classic mini-RPG
import random

while True:
  p1_hp = 100
  p2_hp = 100
  heals_left = 5
  enemy_charging = False

  print("\n⚔️  --- A WILD ENEMY APPEARS! ---  ⚔️")

  while p1_hp > 0 and p2_hp > 0:
    print(f"\n❤️  Your HP: {p1_hp} | 👹 Enemy HP: {p2_hp} | 🧪 Heals Left: {heals_left}")
    if enemy_charging:
      print("⚠️  WARNING: The enemy is charging a heavy attack!")

    move = input('🎮 Choose (Attack / Heal / Block): ').strip().lower()
    blocking = False

    if move == 'attack':
      p1_att = random.randint(5, 10)
      p2_hp -= p1_att
      print(f"🗡️  You hit the enemy for {p1_att} DMG!")

    elif move == 'block':
      blocking = True
      print("🛡️  You raise your guard!")

    elif move == 'heal':
      if heals_left > 0:
        p1_heal = random.randint(11, 15)
        p1_hp = min(100, p1_hp + p1_heal)
        heals_left -= 1
        print(f"🧪 You healed yourself for {p1_heal} HP! ({heals_left} heals left)")
      else:
        print("❌ No heals left! You waste your turn.")

    else:
      print("❓ Invalid move — choose again.")
      continue

    if p2_hp <= 0:
      print("\n🎉 You have defeated the enemy! Victory!")
      break

    # Enemy Turn
    if enemy_charging:
      p2_att = random.randint(12, 18)
      enemy_charging = False
      if blocking:
        dmg = p2_att // 3
        p1_hp -= dmg
        print(f"🛡️  You blocked the heavy attack! Took only {dmg} DMG.")
      else:
        p1_hp -= p2_att
        print(f"🔥 Heavy attack landed! You took {p2_att} DMG!")
      continue

    if random.randint(1, 5) == 1:
      enemy_charging = True
      print("💢 The enemy coils back, charging a heavy attack!")
      continue

    p2_att = random.randint(6, 12)

    if blocking:
      dmg = p2_att // 3
      p1_hp -= dmg
      print(f"🛡️  You blocked the attack! Took only {dmg} DMG.")
    else:
      p1_hp -= p2_att
      print(f"💥 You got hit! Took {p2_att} DMG.")

  if p1_hp <= 0:
    print("\n💀 You lost! Game over.")

  again = input("\n🔁 Play again? (y/n): ").strip().lower()
  if again != 'y':
    print("👋 Thanks for playing!")
    break
