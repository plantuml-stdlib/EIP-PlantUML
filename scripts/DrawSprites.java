import java.awt.*;
import java.awt.geom.*;
import java.awt.image.BufferedImage;
import java.io.File;
import javax.imageio.ImageIO;

/**
 * Draws the sprites that are redrawn from the icons of enterpriseintegrationpatterns.com
 * (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/) in the style of this library.
 *
 * Run in this folder: java DrawSprites.java
 * Then encode every PNG with ./encodesprite.sh and run mergePuml.py.
 */
public class DrawSprites {
    static BufferedImage image;
    static Graphics2D g;

    static void start(int width, int height) {
        image = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);
        g = image.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_STROKE_CONTROL, RenderingHints.VALUE_STROKE_PURE);
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, width, height);
        g.setColor(Color.BLACK);
        g.setStroke(new BasicStroke(1.3f));
    }

    /** A canvas with the same small pipe as the dead letter channel at its top. */
    static void startWithPipe(int height) throws Exception {
        BufferedImage source = ImageIO.read(new File("../sprites/dead_letter_queue.png"));
        start(source.getWidth(), height);
        g.drawImage(source.getSubimage(0, 0, source.getWidth(), 38), 0, 0, null);
    }

    static void save(String name) throws Exception {
        ImageIO.write(image, "png", new File("../sprites/" + name + ".png"));
    }

    static void line(double x1, double y1, double x2, double y2) {
        g.draw(new Line2D.Double(x1, y1, x2, y2));
    }

    /** A horizontal arrow from x1 to x2, in either direction. */
    static void arrow(double x1, double x2, double y) {
        arrow(x1, y, x2, y);
    }

    static void arrow(double x1, double y1, double x2, double y2) {
        double length = Math.hypot(x2 - x1, y2 - y1);
        double dx = (x2 - x1) / length, dy = (y2 - y1) / length;
        line(x1, y1, x2 - 8 * dx, y2 - 8 * dy);
        Path2D head = new Path2D.Double();
        head.moveTo(x2, y2);
        head.lineTo(x2 - 10 * dx - 4 * dy, y2 - 10 * dy + 4 * dx);
        head.lineTo(x2 - 10 * dx + 4 * dy, y2 - 10 * dy - 4 * dx);
        head.closePath();
        g.fill(head);
    }

    static void dot(double x, double y) {
        g.fill(new Ellipse2D.Double(x - 3, y - 3, 6, 6));
    }

    static void diamond(double x, double y) {
        Path2D diamond = new Path2D.Double();
        diamond.moveTo(x - 6, y);
        diamond.lineTo(x, y - 6);
        diamond.lineTo(x + 6, y);
        diamond.lineTo(x, y + 6);
        diamond.closePath();
        g.fill(diamond);
    }

    /** One input that is switched to one of three outputs. */
    static void routerSwitch(double y) {
        line(2, y, 34, y);
        dot(34, y);
        line(34, y, 74, y - 19);
        for (int i = -1; i <= 1; i++) {
            dot(74, y + 19 * i);
            line(74, y + 19 * i, 98, y + 19 * i);
        }
    }

    /** An arrow that splits into two. */
    static void subscription() {
        line(2, 30, 34, 30);
        line(34, 15, 34, 45);
        arrow(34, 74, 15);
        arrow(34, 74, 45);
    }

    /** A white box around a center point. */
    static void box(double x, double y, double width, double height) {
        Shape box = new Rectangle2D.Double(x - width / 2, y - height / 2, width, height);
        g.setColor(Color.WHITE);
        g.fill(box);
        g.setColor(Color.BLACK);
        g.draw(box);
    }

    /** The icon of the VS Code extension: a pipe with a splitting arrow. */
    static void extensionIcon() throws Exception {
        image = new BufferedImage(256, 256, BufferedImage.TYPE_INT_ARGB);
        g = image.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_STROKE_CONTROL, RenderingHints.VALUE_STROKE_PURE);
        g.setColor(new Color(0x1F4E79));
        g.fill(new RoundRectangle2D.Double(0, 0, 256, 256, 48, 48));
        g.setColor(Color.WHITE);
        g.setStroke(new BasicStroke(9, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND));
        g.draw(new Arc2D.Double(36, 38, 44, 70, 90, 180, Arc2D.OPEN));
        line(58, 38, 198, 38);
        line(58, 108, 198, 108);
        g.draw(new Ellipse2D.Double(176, 38, 44, 70));
        line(40, 178, 104, 178);
        line(104, 142, 104, 214);
        for (int y : new int[] {142, 178, 214}) {
            line(104, y, 184, y);
            Path2D head = new Path2D.Double();
            head.moveTo(216, y);
            head.lineTo(184, y - 14);
            head.lineTo(184, y + 14);
            head.closePath();
            g.fill(head);
        }
        ImageIO.write(image, "png", new File("../vscode/icon.png"));
    }

    public static void main(String[] args) throws Exception {
        extensionIcon();

        startWithPipe(62);
        arrow(30, 96, 51);
        save("p2p_channel");

        startWithPipe(82);
        line(30, 61, 60, 61);
        line(60, 47, 60, 75);
        for (int y : new int[] {47, 61, 75}) arrow(60, 96, y);
        save("pubsub_channel");

        startWithPipe(38);
        for (int x : new int[] {33, 58, 83}) box(x, 18.5, 14, 14);
        save("datatype_channel");

        start(110, 84);
        double[][] systems = {{55, 8}, {55, 76}, {14, 25}, {96, 25}, {14, 59}, {96, 59}};
        for (double[] s : systems) line(55, 42, s[0], s[1]);
        for (double[] s : systems) box(s[0], s[1], 22, 13);
        g.fill(new Rectangle2D.Double(43, 34, 24, 16));
        save("message_broker");

        start(106, 36);
        arrow(2, 35, 18);
        arrow(71, 104, 18);
        box(53, 18, 36, 28);
        save("filter");

        // Application, adapter and channel, so that it fits any layout direction.
        start(126, 44);
        box(17, 22, 30, 34);
        line(32, 22, 46, 22);
        Path2D adapter = new Path2D.Double();
        adapter.moveTo(46, 3);
        adapter.lineTo(64, 11);
        adapter.lineTo(64, 33);
        adapter.lineTo(46, 41);
        adapter.closePath();
        g.draw(adapter);
        arrow(80, 92, 22);
        arrow(80, 68, 22);
        g.draw(new Arc2D.Double(95, 12, 10, 20, 90, 180, Arc2D.OPEN));
        line(100, 12, 118, 12);
        line(100, 32, 118, 32);
        g.draw(new Ellipse2D.Double(113, 12, 10, 20));
        save("channel_adapter");

        start(118, 54);
        routerSwitch(27);
        for (int i = -1; i <= 1; i++) box(105, 27 + 19 * i, 14, 13);
        save("content_based_router");

        start(100, 74);
        routerSwitch(24);
        Stroke solid = g.getStroke();
        g.setStroke(new BasicStroke(1.3f, BasicStroke.CAP_BUTT, BasicStroke.JOIN_MITER, 10,
                new float[] {3, 3}, 0));
        line(54, 16, 54, 62);
        g.setStroke(solid);
        arrow(54, 73, 54, 57);
        save("dynamic_router");

        start(106, 60);
        subscription();
        g.setStroke(new BasicStroke(2.6f));
        g.draw(new Arc2D.Double(84, 3, 12, 14, 0, 180, Arc2D.OPEN));
        g.fill(new RoundRectangle2D.Double(80, 10, 20, 15, 4, 4));
        save("durable_subscriber");

        start(80, 60);
        subscription();
        save("nondurable_subscriber");

        start(108, 54);
        box(64, 27, 84, 50);
        arrow(2, 42, 27);
        g.draw(new Ellipse2D.Double(42, 13, 28, 28));
        g.setFont(new Font(Font.SANS_SERIF, Font.BOLD, 20));
        g.drawString("?", 56 - g.getFontMetrics().stringWidth("?") / 2f, 34);
        arrow(70, 90, 27);
        diamond(95, 27);
        save("selective_consumer");

        start(108, 54);
        box(64, 27, 84, 50);
        arrow(2, 56, 27);
        g.draw(new Arc2D.Double(46, 9, 36, 36, 0, 160, Arc2D.OPEN));
        g.draw(new Arc2D.Double(46, 9, 36, 36, 200, 160, Arc2D.OPEN));
        arrow(49.5, 13.5, 46.5, 24);
        diamond(82, 27);
        save("polling_consumer");

        start(108, 60);
        box(64, 30, 84, 56);
        arrow(2, 50, 30);
        for (int y : new int[] {12, 30, 48}) {
            arrow(50, 30, 85, y);
            diamond(91, y);
        }
        save("competing_consumers");

        startWithPipe(84);
        arrow(30, 96, 48);
        g.draw(new Ellipse2D.Double(50, 56, 26, 8));
        line(50, 60, 50, 78);
        line(76, 60, 76, 78);
        g.draw(new Arc2D.Double(50, 74, 26, 8, 180, 180, Arc2D.OPEN));
        save("guaranteed_delivery");
    }
}
