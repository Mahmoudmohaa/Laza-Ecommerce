import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import '../models/product_model.dart';

class FavoritesService {
  // Singleton Pattern
  static final FavoritesService _instance = FavoritesService._internal();
  factory FavoritesService() => _instance;
  FavoritesService._internal();

  // الوصول لمسار المفضلة في الفايربيز
  CollectionReference get _favRef {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) {
      throw Exception("User must be logged in");
    }
    return FirebaseFirestore.instance
        .collection('favorites')
        .doc(user.uid)
        .collection('items');
  }

  // التبديل (Toggle): لو موجود يحذفه، لو مش موجود يضيفه
  Future<void> toggleFavorite(Product product) async {
    final user = FirebaseAuth.instance.currentUser;
    if (user == null) return;

    final docRef = _favRef.doc(product.id.toString());
    final docSnapshot = await docRef.get();

    if (docSnapshot.exists) {
      // حذف من المفضلة
      await docRef.delete();
    } else {
      // إضافة للمفضلة
      await docRef.set({
        'id': product.id,
        'title': product.title,
        'price': product.price,
        'imageUrl': product.imageUrl,
        'description': product.description,
      });
    }
  }

  // حذف مباشر (نحتاجه لزر الحذف في شاشة المفضلة)
  Future<void> removeFromFavorites(Product product) async {
    await _favRef.doc(product.id.toString()).delete();
  }

  // جلب البيانات كـ Stream (لشاشة المفضلة)
  Stream<QuerySnapshot> getFavoritesStream() {
    return _favRef.snapshots();
  }

  // التحقق من حالة منتج معين كـ Stream (لشاشة التفاصيل لتلوين القلب)
  Stream<bool> isFavoriteStream(int productId) {
    return _favRef
        .doc(productId.toString())
        .snapshots()
        .map((snapshot) => snapshot.exists);
  }
}
