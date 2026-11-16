package R;

import android.text.InputFilter;
import android.text.method.PasswordTransformationMethod;
import android.text.method.TransformationMethod;
import android.util.SparseArray;
import android.widget.TextView;

/* JADX INFO: loaded from: classes.dex */
public final class f extends P.e {
    public final TextView g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final d f588h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f589i = true;

    public f(TextView textView) {
        this.g = textView;
        this.f588h = new d(textView);
    }

    @Override // P.e
    public final void S(boolean z2) {
        if (z2) {
            Z();
        }
    }

    @Override // P.e
    public final void T(boolean z2) {
        this.f589i = z2;
        Z();
        TextView textView = this.g;
        textView.setFilters(u(textView.getFilters()));
    }

    public final void Z() {
        TextView textView = this.g;
        TransformationMethod transformationMethod = textView.getTransformationMethod();
        if (this.f589i) {
            if (!(transformationMethod instanceof j) && !(transformationMethod instanceof PasswordTransformationMethod)) {
                transformationMethod = new j(transformationMethod);
            }
        } else if (transformationMethod instanceof j) {
            transformationMethod = ((j) transformationMethod).f593a;
        }
        textView.setTransformationMethod(transformationMethod);
    }

    @Override // P.e
    public final InputFilter[] u(InputFilter[] inputFilterArr) {
        if (!this.f589i) {
            SparseArray sparseArray = new SparseArray(1);
            for (int i2 = 0; i2 < inputFilterArr.length; i2++) {
                InputFilter inputFilter = inputFilterArr[i2];
                if (inputFilter instanceof d) {
                    sparseArray.put(i2, inputFilter);
                }
            }
            if (sparseArray.size() == 0) {
                return inputFilterArr;
            }
            int length = inputFilterArr.length;
            InputFilter[] inputFilterArr2 = new InputFilter[inputFilterArr.length - sparseArray.size()];
            int i3 = 0;
            for (int i4 = 0; i4 < length; i4++) {
                if (sparseArray.indexOfKey(i4) < 0) {
                    inputFilterArr2[i3] = inputFilterArr[i4];
                    i3++;
                }
            }
            return inputFilterArr2;
        }
        int length2 = inputFilterArr.length;
        int i5 = 0;
        while (true) {
            d dVar = this.f588h;
            if (i5 >= length2) {
                InputFilter[] inputFilterArr3 = new InputFilter[inputFilterArr.length + 1];
                System.arraycopy(inputFilterArr, 0, inputFilterArr3, 0, length2);
                inputFilterArr3[length2] = dVar;
                return inputFilterArr3;
            }
            if (inputFilterArr[i5] == dVar) {
                return inputFilterArr;
            }
            i5++;
        }
    }
}
