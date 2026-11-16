package R;

import android.text.Editable;
import androidx.emoji2.text.t;

/* JADX INFO: loaded from: classes.dex */
public final class a extends Editable.Factory {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final Object f582a = new Object();
    public static volatile a b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static Class f583c;

    @Override // android.text.Editable.Factory
    public final Editable newEditable(CharSequence charSequence) {
        Class cls = f583c;
        return cls != null ? new t(cls, charSequence) : super.newEditable(charSequence);
    }
}
