package I0;

import android.os.Parcel;
import android.os.Parcelable;
import android.text.TextUtils;

/* JADX INFO: loaded from: classes.dex */
public final class I extends O.b {
    public static final Parcelable.Creator<I> CREATOR = new G0.d(1);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public CharSequence f292i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f293j;

    public I(Parcel parcel, ClassLoader classLoader) {
        super(parcel, classLoader);
        this.f292i = (CharSequence) TextUtils.CHAR_SEQUENCE_CREATOR.createFromParcel(parcel);
        this.f293j = parcel.readInt() == 1;
    }

    public final String toString() {
        return "TextInputLayout.SavedState{" + Integer.toHexString(System.identityHashCode(this)) + " error=" + ((Object) this.f292i) + "}";
    }

    @Override // O.b, android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        super.writeToParcel(parcel, i2);
        TextUtils.writeToParcel(this.f292i, parcel, i2);
        parcel.writeInt(this.f293j ? 1 : 0);
    }
}
