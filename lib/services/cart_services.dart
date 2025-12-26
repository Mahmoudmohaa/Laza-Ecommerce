import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import '../models/product_model.dart';

class CartService {
  // Singleton Pattern
  static final CartService _instance = CartService._internal();
  factory CartService() => _instance;
  CartService._internal();

  // الوصول إلى مجموعة "items" داخل وثيقة المستخدم في الكولكشن "carts"
  // المسار: carts/{userId}/items
  CollectionReference get _cartRef {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) {
      throw Exception("User must be logged in to access cart");
    }
    return FirebaseFirestore.instance
        .collection('carts')
        .doc(user.uid)
        .collection('items');
  }

  // إضافة منتج (أو زيادة الكمية إذا كان موجوداً)
  Future<void> addToCart(Product product) async {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) return;

    final docRef = _cartRef.doc(product.id.toString());
    final docSnapshot = await docRef.get();

    if (docSnapshot.exists) {
      // إذا المنتج موجود، زود الكمية
      await docRef.update({'qty': FieldValue.increment(1)});
    } else {
      // إذا جديد، أضف بياناته
      await docRef.set({
        'id': product.id,
        'title': product.title,
        'price': product.price,
        'imageUrl': product.imageUrl,
        'description': product.description,
        'qty': 1,
      });
    }
  }

  // حذف منتج (أو تقليل الكمية)
  Future<void> removeFromCart(Product product) async {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) return;

    final docRef = _cartRef.doc(product.id.toString());
    final docSnapshot = await docRef.get();

    if (docSnapshot.exists) {
      final int currentQty = docSnapshot.get('qty');
      if (currentQty > 1) {
        // تقليل الكمية
        await docRef.update({'qty': FieldValue.increment(-1)});
      } else {
        // حذف نهائي
        await docRef.delete();
      }
    }
  }

  // تفريغ السلة بالكامل
  Future<void> clearCart() async {
    final snapshot = await _cartRef.get();
    for (var doc in snapshot.docs) {
      await doc.reference.delete();
    }
  }

  // دالة لجلب البيانات كـ Stream (تحديث لحظي للشاشة)
  Stream<QuerySnapshot> getCartStream() {
    return _cartRef.snapshots();
  }

  // دالة مساعدة لحساب المجموع من البيانات القادمة من فايربيز
  double calculateTotal(List<QueryDocumentSnapshot> docs) {
    double total = 0;
    for (var doc in docs) {
      final data = doc.data() as Map<String, dynamic>;
      total += (data['price'] as num) * (data['qty'] as num);
    }
    return total;
  }
}
