import 'dart:typed_data';
import 'package:http/http.dart' as http;
import 'dart:convert';

class AtlasAIService {
  // Bilgisayarının yerel IP adresi veya simülatör kullanıyorsan 10.0.2.2 (Android) / localhost (iOS)
  static const String apiUrl = "http://localhost:8000/generate";

  Future<String?> generateImage(String prompt) async {
    try {
      final response = await http.post(
        Uri.parse(apiUrl),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode({
          "prompt": prompt,
          "negative_prompt": "low quality, blurry",
          "steps": 30
        }),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return data['full_url']; // Üretilen görselin tam URL'sini döndürür
      } else {
        print("Hata: ${response.body}");
        return null;
      }
    } catch (e) {
      print("Bağlantı Hatası: $e");
      return null;
    }
  }
}
