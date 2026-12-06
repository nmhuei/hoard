package I0;

import android.text.Editable;
import android.text.method.PasswordTransformationMethod;
import android.view.View;
import android.widget.EditText;
import com.fortid.cryptowallet.MainActivity;
import com.google.android.material.textfield.TextInputEditText;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.Locale;

/* JADX INFO: renamed from: I0.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class ViewOnClickListenerC0000a implements View.OnClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f294a;
    public final /* synthetic */ Object b;

    public /* synthetic */ ViewOnClickListenerC0000a(int i2, Object obj) {
        this.f294a = i2;
        this.b = obj;
    }

    /* JADX WARN: Code duplicated, block: B:32:0x006f  */
    /* JADX WARN: Code duplicated, block: B:33:0x007b  */
    @Override // android.view.View.OnClickListener
    public final void onClick(View view) {
        int i2;
        String lowerCase;
        String string;
        String string2;
        switch (this.f294a) {
            case 0:
                C0004e c0004e = (C0004e) this.b;
                EditText editText = c0004e.f300i;
                if (editText == null) {
                    return;
                }
                Editable text = editText.getText();
                if (text != null) {
                    text.clear();
                }
                c0004e.q();
                return;
            case 1:
                ((n) this.b).u();
                return;
            case 2:
                A a2 = (A) this.b;
                EditText editText2 = a2.f;
                if (editText2 == null) {
                    return;
                }
                int selectionEnd = editText2.getSelectionEnd();
                EditText editText3 = a2.f;
                if (editText3 == null || !(editText3.getTransformationMethod() instanceof PasswordTransformationMethod)) {
                    a2.f.setTransformationMethod(PasswordTransformationMethod.getInstance());
                } else {
                    a2.f.setTransformationMethod(null);
                }
                if (selectionEnd >= 0) {
                    a2.f.setSelection(selectionEnd);
                }
                a2.q();
                return;
            case 3:
                ((com.google.android.material.datepicker.m) this.b).I();
                throw null;
            default:
                MainActivity mainActivity = (MainActivity) this.b;
                ArrayList arrayList = mainActivity.f1628y;
                ArrayList<String> arrayList2 = new ArrayList(M0.e.A0(arrayList));
                Iterator it = arrayList.iterator();
                while (it.hasNext()) {
                    Editable text2 = ((TextInputEditText) it.next()).getText();
                    if (text2 == null || (string = text2.toString()) == null) {
                        lowerCase = null;
                    } else {
                        int length = string.length() - 1;
                        int i3 = 0;
                        boolean z2 = false;
                        while (i3 <= length) {
                            char cCharAt = string.charAt(!z2 ? i3 : length);
                            boolean z3 = Character.isWhitespace(cCharAt) || Character.isSpaceChar(cCharAt);
                            if (z2) {
                                if (z3) {
                                    length--;
                                } else {
                                    string2 = string.subSequence(i3, length + 1).toString();
                                    if (string2 != null) {
                                        lowerCase = string2.toLowerCase(Locale.ROOT);
                                        T0.c.d(lowerCase, "toLowerCase(...)");
                                    } else {
                                        lowerCase = null;
                                    }
                                }
                            } else if (z3) {
                                i3++;
                            } else {
                                z2 = true;
                            }
                        }
                        string2 = string.subSequence(i3, length + 1).toString();
                        if (string2 != null) {
                            lowerCase = string2.toLowerCase(Locale.ROOT);
                            T0.c.d(lowerCase, "toLowerCase(...)");
                        } else {
                            lowerCase = null;
                        }
                    }
                    if (lowerCase == null) {
                        lowerCase = "";
                    }
                    arrayList2.add(lowerCase);
                }
                if (!arrayList2.isEmpty()) {
                    for (String str : arrayList2) {
                        T0.c.e(str, "<this>");
                        while (true) {
                            if (i2 >= str.length()) {
                                mainActivity.v();
                                return;
                            }
                            char cCharAt2 = str.charAt(i2);
                            i2 = (Character.isWhitespace(cCharAt2) || Character.isSpaceChar(cCharAt2)) ? i2 + 1 : 0;
                        }
                    }
                }
                mainActivity.y(true);
                mainActivity.f1629z.execute(new B.l(mainActivity, 3, arrayList2));
                return;
        }
    }
}
