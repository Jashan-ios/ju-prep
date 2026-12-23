import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;


const String baseUrl = 'http://localhost:8000';

class AskResponse {
  final String answer;
  final int tokensIn;
  final int tokensOut;
  final String? finishReason;

  const AskResponse({
    required this.answer,
    required this.tokensIn,
    required this.tokensOut,
    this.finishReason,
  });

  factory AskResponse.fromJson(Map<String, dynamic> json) {
    final answer = json['answer'];
    if (answer is! String) {
      throw const FormatException('response is missing "answer"');
    }
    return AskResponse(
      answer: answer,
      tokensIn: json['tokens_in'] as int? ?? 0,
      tokensOut: json['tokens_out'] as int? ?? 0,
      finishReason: json['finish_reason'] as String?,
    );
  }

  bool get wasTruncated => finishReason == 'MAX_TOKENS';
}

Future<AskResponse> ask(String question) async {
  final uri = Uri.parse('$baseUrl/ask');

  try {
    final res = await http
        .post(
          uri,
          headers: {'Content-Type': 'application/json'},
          body: jsonEncode({'question': question}),
        )
        .timeout(const Duration(seconds: 30));

    if (res.statusCode != 200) {
      throw Exception('Server error ${res.statusCode}: ${_detail(res.body)}');
    }

    final decoded = jsonDecode(res.body);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('expected a JSON object');
    }
    return AskResponse.fromJson(decoded);
  } on TimeoutException {
    throw Exception('The server took too long. Try again.');
  } on SocketException catch (e) {
    throw Exception('Cannot reach the server — is uvicorn running? (${e.message})');
  } on http.ClientException catch (e) {
    throw Exception('Cannot reach the server — is uvicorn running? (${e.message})');
  } on FormatException catch (e) {
    throw Exception('The server sent something unexpected (${e.message}).');
  }
}

String _detail(String body) {
  try {
    final decoded = jsonDecode(body);
    if (decoded is Map && decoded['detail'] != null) {
      return decoded['detail'].toString();
    }
  } on FormatException {
    // not JSON at all — fall through to the raw body
  }
  return body.length > 200 ? '${body.substring(0, 200)}…' : body;
}
