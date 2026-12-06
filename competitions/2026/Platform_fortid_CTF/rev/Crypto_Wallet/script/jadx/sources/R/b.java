package R;

import android.os.Bundle;
import android.text.Editable;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputConnection;
import android.view.inputmethod.InputConnectionWrapper;
import android.widget.EditText;
import java.nio.ByteBuffer;

/* JADX INFO: loaded from: classes.dex */
public final class b extends InputConnectionWrapper {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final EditText f584a;
    public final F0.e b;

    public b(EditText editText, InputConnection inputConnection, EditorInfo editorInfo) {
        F0.e eVar = new F0.e(7);
        super(inputConnection, false);
        this.f584a = editText;
        this.b = eVar;
        if (androidx.emoji2.text.i.f1198k != null) {
            androidx.emoji2.text.i iVarA = androidx.emoji2.text.i.a();
            if (iVarA.b() != 1 || editorInfo == null) {
                return;
            }
            if (editorInfo.extras == null) {
                editorInfo.extras = new Bundle();
            }
            androidx.emoji2.text.f fVar = iVarA.f1202e;
            fVar.getClass();
            Bundle bundle = editorInfo.extras;
            Q.b bVar = (Q.b) fVar.f1196c.f260a;
            int iA = bVar.a(4);
            bundle.putInt("android.support.text.emoji.emojiCompat_metadataVersion", iA != 0 ? ((ByteBuffer) bVar.f479d).getInt(iA + bVar.f477a) : 0);
            Bundle bundle2 = editorInfo.extras;
            fVar.f1195a.getClass();
            bundle2.putBoolean("android.support.text.emoji.emojiCompat_replaceAll", false);
        }
    }

    @Override // android.view.inputmethod.InputConnectionWrapper, android.view.inputmethod.InputConnection
    public final boolean deleteSurroundingText(int i2, int i3) {
        Editable editableText = this.f584a.getEditableText();
        this.b.getClass();
        return F0.e.e(this, editableText, i2, i3, false) || super.deleteSurroundingText(i2, i3);
    }

    @Override // android.view.inputmethod.InputConnectionWrapper, android.view.inputmethod.InputConnection
    public final boolean deleteSurroundingTextInCodePoints(int i2, int i3) {
        Editable editableText = this.f584a.getEditableText();
        this.b.getClass();
        return F0.e.e(this, editableText, i2, i3, true) || super.deleteSurroundingTextInCodePoints(i2, i3);
    }
}
