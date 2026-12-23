import 'package:flutter_test/flutter_test.dart';

import 'package:ju_prep/main.dart';

void main() {
  testWidgets('shows the empty state before anything is asked',
      (WidgetTester tester) async {
    await tester.pumpWidget(const JuPrepApp());

    expect(find.text('JU Prep'), findsOneWidget);
    expect(find.text('Ask'), findsOneWidget);
    expect(find.text('Ask a question to get started.'), findsOneWidget);
  });
}
