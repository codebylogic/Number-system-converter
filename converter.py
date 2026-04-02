def decimal_to_binary():
    """डेसिमल नंबर को बाइनरी में बदलने के लिए फंक्शन।"""
    try:
        num = int(input("Decimal नंबर दर्ज करें: "))
        # bin() का उपयोग करके बाइनरी में बदलें और '0b' प्रीफिक्स हटाएं
        binary_output = bin(num).replace("0b", "")
        print(f"✅ बाइनरी डिजिट है: {binary_output}")
    except ValueError:
        print("\n⚠️ कृपया केवल डेसिमल (अंक) ही दर्ज करें।")

def binary_to_decimal():
    """बाइनरी नंबर को डेसिमल में बदलने के लिए फंक्शन।"""
    try:
        binary_str = input("बाइनरी नंबर दर्ज करें: ")
        # int(x, 2) बाइनरी स्ट्रिंग को डेसिमल में बदलता है
        decimal_output = int(binary_str, 2)
        print(f"✅ डेसिमल नंबर है: {decimal_output}")
    except ValueError:
        print("\n⚠️ कृपया केवल बाइनरी डिजिट (0 और 1) ही दर्ज करें।")

def main():
    while True:
        print("\n" + "="*30)
        print("Menu:")
        print("'b' - Decimal to Binary")
        print("'l' - Binary to Decimal")
        print("'e' - Exit")
        print("="*30)
        
        choice = input("अपना विकल्प चुनें: ").lower()
        print("-" * 30)

        if choice == 'e':
            print("\n\t👋 अलविदा! अपना ख्याल रखें। 🫂")
            break
        elif choice == 'b':
            decimal_to_binary()
        elif choice == 'l':
            binary_to_decimal()
        else:
            print("❌ गलत इनपुट! कृपया दोबारा कोशिश करें।")

if __name__ == "__main__":
    main()
          
