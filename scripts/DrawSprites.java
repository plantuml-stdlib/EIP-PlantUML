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
        double direction = Math.signum(x2 - x1);
        line(x1, y, x2 - 8 * direction, y);
        Path2D head = new Path2D.Double();
        head.moveTo(x2, y);
        head.lineTo(x2 - 10 * direction, y - 4);
        head.lineTo(x2 - 10 * direction, y + 4);
        head.closePath();
        g.fill(head);
    }

    /** A white box around a center point. */
    static void box(double x, double y, double width, double height) {
        Shape box = new Rectangle2D.Double(x - width / 2, y - height / 2, width, height);
        g.setColor(Color.WHITE);
        g.fill(box);
        g.setColor(Color.BLACK);
        g.draw(box);
    }

    public static void main(String[] args) throws Exception {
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
    }
}
