package I0;

import K.C0010b;
import android.text.Editable;
import android.text.TextUtils;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.EditText;
import com.google.android.material.textfield.TextInputLayout;
import p013j.C0117c0;

/* JADX INFO: loaded from: classes.dex */
public final class G extends C0010b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final TextInputLayout f291d;

    public G(TextInputLayout textInputLayout) {
        this.f291d = textInputLayout;
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
        TextInputLayout textInputLayout = this.f291d;
        EditText editText = textInputLayout.getEditText();
        Editable text = editText != null ? editText.getText() : null;
        CharSequence hint = textInputLayout.getHint();
        CharSequence error = textInputLayout.getError();
        CharSequence placeholderText = textInputLayout.getPlaceholderText();
        int counterMaxLength = textInputLayout.getCounterMaxLength();
        CharSequence counterOverflowDescription = textInputLayout.getCounterOverflowDescription();
        boolean zIsEmpty = TextUtils.isEmpty(text);
        boolean zIsEmpty2 = TextUtils.isEmpty(hint);
        boolean z2 = textInputLayout.f1930u0;
        boolean zIsEmpty3 = TextUtils.isEmpty(error);
        boolean z3 = (zIsEmpty3 && TextUtils.isEmpty(counterOverflowDescription)) ? false : true;
        String string = !zIsEmpty2 ? hint.toString() : "";
        B b = textInputLayout.b;
        C0117c0 c0117c0 = b.b;
        if (c0117c0.getVisibility() == 0) {
            accessibilityNodeInfo.setLabelFor(c0117c0);
            accessibilityNodeInfo.setTraversalAfter(c0117c0);
        } else {
            accessibilityNodeInfo.setTraversalAfter(b.f282d);
        }
        if (!zIsEmpty) {
            accessibilityNodeInfo.setText(text);
        } else if (!TextUtils.isEmpty(string)) {
            accessibilityNodeInfo.setText(string);
            if (!z2 && placeholderText != null) {
                accessibilityNodeInfo.setText(string + ", " + ((Object) placeholderText));
            }
        } else if (placeholderText != null) {
            accessibilityNodeInfo.setText(placeholderText);
        }
        if (!TextUtils.isEmpty(string)) {
            accessibilityNodeInfo.setHintText(string);
            accessibilityNodeInfo.setShowingHintText(zIsEmpty);
        }
        if (text == null || text.length() != counterMaxLength) {
            counterMaxLength = -1;
        }
        accessibilityNodeInfo.setMaxTextLength(counterMaxLength);
        if (z3) {
            if (zIsEmpty3) {
                error = counterOverflowDescription;
            }
            accessibilityNodeInfo.setError(error);
        }
        C0117c0 c0117c1 = textInputLayout.f1907j.f382y;
        if (c0117c1 != null) {
            accessibilityNodeInfo.setLabelFor(c0117c1);
        }
        textInputLayout.f1896c.b().n(gVar);
    }

    @Override // K.C0010b
    public final void e(View view, AccessibilityEvent accessibilityEvent) {
        super.e(view, accessibilityEvent);
        this.f291d.f1896c.b().o(accessibilityEvent);
    }
}
