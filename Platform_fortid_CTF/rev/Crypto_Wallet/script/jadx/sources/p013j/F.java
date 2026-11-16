package p013j;

import C.g;
import K.C0012d;
import K.InterfaceC0011c;
import K.J;
import android.app.Activity;
import android.content.ClipData;
import android.os.Build;
import android.text.Selection;
import android.text.Spannable;
import android.view.DragEvent;
import android.view.View;
import android.widget.TextView;

/* JADX INFO: loaded from: classes.dex */
public abstract class F {
    public static boolean a(DragEvent dragEvent, TextView textView, Activity activity) {
        InterfaceC0011c gVar;
        activity.requestDragAndDropPermissions(dragEvent);
        int offsetForPosition = textView.getOffsetForPosition(dragEvent.getX(), dragEvent.getY());
        textView.beginBatchEdit();
        try {
            Selection.setSelection((Spannable) textView.getText(), offsetForPosition);
            ClipData clipData = dragEvent.getClipData();
            if (Build.VERSION.SDK_INT >= 31) {
                gVar = new g(clipData, 3);
            } else {
                C0012d c0012d = new C0012d();
                c0012d.b = clipData;
                c0012d.f441c = 3;
                gVar = c0012d;
            }
            J.h(textView, gVar.m());
            return true;
        } finally {
            textView.endBatchEdit();
        }
    }

    public static boolean b(DragEvent dragEvent, View view, Activity activity) {
        InterfaceC0011c gVar;
        activity.requestDragAndDropPermissions(dragEvent);
        ClipData clipData = dragEvent.getClipData();
        if (Build.VERSION.SDK_INT >= 31) {
            gVar = new g(clipData, 3);
        } else {
            C0012d c0012d = new C0012d();
            c0012d.b = clipData;
            c0012d.f441c = 3;
            gVar = c0012d;
        }
        J.h(view, gVar.m());
        return true;
    }
}
