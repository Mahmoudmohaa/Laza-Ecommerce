class Product {
  final int id;
  final String title;
  final String description;
  final double price;
  final String imageUrl;

  Product({
    required this.id,
    required this.title,
    required this.description,
    required this.price,
    required this.imageUrl,
  });

  factory Product.fromJson(Map<String, dynamic> json) {
    // 1. استخراج قائمة الصور
    // قد تأتي الصور أحياناً كسلسلة نصية مشوهة، لذا نتحوط لذلك
    List<dynamic> imagesList = [];
    if (json['images'] != null && json['images'] is List) {
      imagesList = json['images'];
    }

    // 2. اختيار الصورة الأولى كصورة رئيسية
    // إذا كانت القائمة فارغة، نستخدم الصورة البديلة
    String mainImage = (imagesList.isNotEmpty)
        ? imagesList[0]
        : "https://via.placeholder.com/150";

    // تصحيح إضافي: بعض الروابط في هذا الـ API قد تحتوي على أقواس زائدة أو تكون غير نظيفة
    // سنقوم بتنظيفها للتأكد
    if (mainImage.startsWith('["') && mainImage.endsWith('"]')) {
      mainImage = mainImage.replaceAll('["', '').replaceAll('"]', '');
    }

    return Product(
      id: json['id'] ?? 0,
      title: json['title'] ?? "No Name",
      description:
          json['description'] ?? "No description available for this product.",
      price: (json['price'] as num?)?.toDouble() ?? 0.0,
      imageUrl: mainImage, // نمرر هنا الصورة التي استخرجناها
    );
  }
}
